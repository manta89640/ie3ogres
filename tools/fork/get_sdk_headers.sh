#!/usr/bin/env bash
# Download the Twl SDK family listed in INSTALL.md and install only their headers
# into lib/*/include (gitignored).  Usage: tools/fork/get_sdk_headers.sh [download-dir]
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
dl="${1:-$(mktemp -d)}"
mkdir -p "$dl"
base=https://twlsdk.randommeaninglesscharacters.com/download
fetch() { [ -f "$dl/$(basename "$1")" ] || wget -q -O "$dl/$(basename "$1")" "$base/$1"; }
unz() { local d="$dl/x_$(basename "$1" .zip)"; rm -rf "$d"; mkdir -p "$d"; unzip -q -o "$dl/$(basename "$1")" -d "$d"; echo "$d"; }
for z in TwlSDK/TwlSDK-5_4-20091225a.zip TwlSDK/TwlSDK-5_4-patch1-20100204.zip \
         TwlSystem/TwlSystem-2_2_0-20090805.zip TwlWiFi/TwlWiFi-3_0-20081027.zip \
         TwlWiFi/TwlWiFi-3_3-20090731.zip TwlDWC/TwlDWC-5_3-patch1-20091029-jp.zip; do fetch "$z"; done
inc() { find "$1" -maxdepth 4 -type d -path "*/$2/include" -not -path "*/cache/*" | head -1; }
L="$root/lib"
d=$(unz TwlSDK-5_4-20091225a.zip);            rm -rf "$L/TwlSDK/include";    cp -R "$(inc "$d" TwlSDK)" "$L/TwlSDK/include"
d=$(unz TwlSDK-5_4-patch1-20100204.zip);      cp -R "$(inc "$d" TwlSDK)/." "$L/TwlSDK/include/"
d=$(unz TwlSystem-2_2_0-20090805.zip);        rm -rf "$L/TwlSystem/include"; cp -R "$(inc "$d" TwlSystem)" "$L/TwlSystem/include"
d=$(unz TwlWiFi-3_0-20081027.zip);            rm -rf "$L/TwlWiFi/include";   cp -R "$(inc "$d" TwlWiFi)" "$L/TwlWiFi/include"
d=$(unz TwlWiFi-3_3-20090731.zip);            cp -R "$(inc "$d" TwlWiFi)/." "$L/TwlWiFi/include/"
d=$(unz TwlDWC-5_3-patch1-20091029-jp.zip);   rm -rf "$L/TwlDWC_dl/include"; cp -R "$(inc "$d" TwlDWC)" "$L/TwlDWC_dl/include"
echo "SDK headers installed"
