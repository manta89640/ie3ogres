#include "image.hpp"

#include <cstdlib>
#include <cstring>
#include <vector>

int main(int argc, char **argv)
{
    if ((strcmp("-h", argv[1]) == 0)) {
show_help:
        fprintf(stderr, "usage: image [-h] (-d | -c) input output --type TYPE [--opt true|false]\n");
        fprintf(stderr, "\nImage data conversion.\n");
        fprintf(stderr, "\noptions:\n");
        fprintf(stderr, "\tinput\tInput path\n");
        fprintf(stderr, "\toutput\tOutput path\n");
        fprintf(stderr, "\t-h\tShow this help message and exit\n");
        fprintf(stderr, "\t-d\tDecode\n");
        fprintf(stderr, "\t-c\tEncode\n");
        fprintf(stderr, "\t--type\tData type: (CP | PSC | PSCM | BPM)\n");
        fprintf(stderr, "\t--opt\tTile optimisation (set to false by default)\n");
        return 1;
    } else if (strcmp("-d", argv[1]) == 0) {
        fprintf(stderr, "image: decoding is not supported, use the python script instead\n");
        return 1;
    } else if ((argc > 5) && (strcmp("-c", argv[1]) == 0) && (strcmp("--type", argv[4]) == 0)) {
        PAC::Type type;
        if (strcmp("BPM", argv[5]) == 0) {
            type = PAC::TYPE_BPM;
        } else if (strcmp("CP", argv[5]) == 0) {
            type = PAC::TYPE_CP;
        } else if (strcmp("PSC", argv[5]) == 0) {
            type = PAC::TYPE_PSC;
        } else if (strcmp("PSCM", argv[5]) == 0) {
            type = PAC::TYPE_PSCM;
        } else {
            fprintf(stderr, "image: unknown type: %s\n", argv[5]);
            return 1;
        }

        if (type == PAC::TYPE_BPM) {
            std::vector<uint8_t> pac;
            if (!PngToTexturePac(argv[2], pac)) {
                return 1;
            }
            FILE *out = fopen(argv[3], "wb");
            if (!out) {
                fprintf(stderr, "image: could not open %s\n", argv[3]);
                return 1;
            }
            fwrite(pac.data(), pac.size(), 1, out);
            fclose(out);
            return 0;
        }

        Image *image = LoadPng(argv[2]);
        if (image == NULL) {
            return 1;
        }

        PAC::Metadata *metadata = NULL;
        size_t metadata_size = 0;
        if (type == PAC::TYPE_BPM || type == PAC::TYPE_PSCM) {
            if (!LoadConfig(argv[2], image, metadata, &metadata_size)) {
                return 1;
            }
        }

        bool ret;
        uint8_t *chara = NULL;
        size_t chara_size = 0;
        uint16_t *screen = NULL;
        size_t screen_size = 0;
        bool opt = (image->width >= 256) && (image->height >= 192);
        if ((argc > 7) && (strcmp("--opt", argv[6]) == 0)) {
            if (strcmp("true", argv[7]) == 0) {
                opt = true;
            } else if (strcmp("false", argv[7]) == 0) {
                opt = false;
            } else {
                fprintf(stderr, "image: --opt expects true or false, got: %s\n", argv[7]);
                FreeImage(image);
                if (metadata) free(metadata);
                return 1;
            }
        }
        if (type == PAC::TYPE_CP) {
            opt = false;
        }
        if (opt) {
            ret = BmpToCharAndScreenOpt(image, chara, screen, &chara_size, &screen_size);
        } else {
            ret = BmpToCharAndScreen(image, chara, screen, &chara_size, &screen_size);
        }
        if (!ret) {
            FreeImage(image);
            if (metadata) free(metadata);
            return 1;
        }
        uint16_t *palette = NULL;
        size_t palette_size = 0;
        if (!PaletteToBGR555(image->palette, image->format, palette, &palette_size)) {
            FreeImage(image);
            free(chara);
            free(screen);
            if (metadata) free(metadata);
            return 1;
        }
        void *pac = NULL;
        size_t pac_size = 0;
        if (!ImageToPac(image,
                        palette, palette_size,
                        chara, chara_size,
                        screen, screen_size,
                        metadata, metadata_size,
                        type, pac, &pac_size))
        {
            FreeImage(image);
            free(palette);
            free(chara);
            free(screen);
            if (metadata) free(metadata);
            return 1;
        }

        FILE *out = fopen(argv[3], "wb");
        if (!out) {
            FreeImage(image);
            free(palette);
            free(chara);
            free(screen);
            if (metadata) free(metadata);
            return 1;
        }
        fwrite(pac, pac_size, 1, out);
        fclose(out);

        FreeImage(image);
        free(palette);
        free(chara);
        free(screen);
        if (metadata) free(metadata);
        return 0;
    } else if ((strcmp("-c", argv[1]) == 0) && (strcmp("--type", argv[4]) != 0)) {
        fprintf(stderr, "image: data type flag missing (--type)\n");
        goto show_help;
    } else {
        goto show_help;
    }
    return 0;
}
