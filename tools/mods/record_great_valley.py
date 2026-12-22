"""Record the Great Valley move list with the in-game Hissatsu Debug recorder."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

from great_valley import GameData, LEARN, MANUALS, ROOT, UNITS, WEAR

COMBINATIONS = {
    466:(3,11), 467:(11,3,10), 473:(3,2,4), 484:(5,10),
    485:(6,7,8), 486:(8,9), 487:(8,9,10), 495:(2,4), 496:(10,9,11),
}
ROM = ROOT/'build/ie3ogre.jp.nds'
RECORDER = ROOT/'tools/mods/test_hissatsu_debug.py'


def jobs():
    game = GameData()
    moves = game.load_commands()
    names = {p['unitNo']:p['nickname'] for p in game.load_players()}
    owners = {cmd:n for n,row in enumerate(LEARN,1) for cmd in row[::2] if cmd>=466}
    ids = {c['id'] for c in moves if 109000<=c['actCode']<110000}
    assert ids == set(owners) | set(MANUALS.values())
    for variant in [0,1]:
        for cmd in sorted(ids,key=lambda x:(COMBINATIONS[x][0] if x in COMBINATIONS else owners[x],x)):
            move = moves[cmd]
            act = move['actCodeAlt' if variant else 'actCode']
            if not act:
                continue
            cast = COMBINATIONS.get(cmd,(owners.get(cmd),))
            assert len(cast)==move['partnerCount']+1
            players = [UNITS[n-1] for n in cast]
            label = ' + '.join(f'#{n:02d} {names[u]}' for n,u in zip(cast,players))
            folder = ('Shoot Chain' if move['flags'] & 8 else 'Shoot Blocks') if variant else 'Moves'
            path = Path(folder)/f'{cast[0]:02d} - {move["name"]}.mp4'
            args = ['--cmd',cmd,'--variant',variant,'--side',1,'--home-wear',WEAR,'--away-wear',5,
                    '--stadium',3,'--caster',players[0],'--partner1',(players+[0,0])[1],
                    '--partner2',(players+[0,0])[2], '--defender',{5:25,6:31,7:21,8:29}[move['category']],
                    '--outcome',2 if variant or move['category']==8 else int(move['category']==6),
                    '--tail-frames',24,'--max-frames',1800]
            args.extend(['--shirts',*(list(cast)+[0,0])[:3],{5:5,6:11,7:1,8:9}[move['category']]])
            yield path,cmd,act,label,list(map(str,args))


def record(out):
    out.mkdir(parents=True,exist_ok=True)
    log = out.parent/'recording-logs'
    log.mkdir(exist_ok=True)
    with ROM.open('rb') as stream:
        fingerprint=hashlib.file_digest(stream,'sha256').hexdigest()
    def capture(job):
        path,cmd,act,label,args=job
        clip=out/path
        report=log/f'{act}.txt'
        key = fingerprint + " " + " ".join(args)
        if not (clip.exists() and report.exists() and report.read_text().startswith(key)):
            print('Recording',path,label,flush=True)
            process=subprocess.run([sys.executable,RECORDER,clip,*args],capture_output=True,text=True)
            if process.returncode or f'act={act})' not in process.stdout or '1800 frames' in process.stdout:
                print(process.stdout[-260:],process.stderr[-500:],flush=True)
                raise RuntimeError(path)
            report.write_text(key+'\n'+process.stdout)
        streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',clip]))['streams']
        video,audio=streams
        frames=int(video['nb_frames'])
        assert video['width']==768 and video['height']==576 and audio['codec_type']=='audio'
        assert 60<frames<1800 and abs(float(video['duration'])-float(audio['duration'])) < 0.12
        print('Verified',act,frames,flush=True)
        return [path,cmd,act,label,frames,hashlib.sha256(clip.read_bytes()).hexdigest()]

    with (out/'Clips.csv').open('w',encoding='utf-8-sig') as sheet:
        writer=csv.writer(sheet)
        writer.writerow(['File','Move ID','Act','Caster and partners','Frames','SHA-256'])
        with ThreadPoolExecutor(max_workers=3) as pool:
            for row in pool.map(capture,jobs()):
                writer.writerow(row)
                sheet.flush()


if __name__=='__main__':
    record(Path(sys.argv[1]))
