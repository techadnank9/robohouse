#!/bin/sh
# Download the unmodified NuGet archives with curl: .NET restore networking is
# unavailable in the restricted macOS builder. Never disable TLS verification.
set -eu
check_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
feed="$check_dir/.deps/packages"
mkdir -p "$feed"
fetch() {
    package=$1 version=$2 digest=$3
    archive="$feed/$package.$version.nupkg"
    if [ ! -f "$archive" ]; then
        curl --fail --silent --show-error --location --retry 2 \
            "https://api.nuget.org/v3-flatcontainer/$package/$version/$package.$version.nupkg" \
            -o "$archive.tmp"
        mv "$archive.tmp" "$archive"
    fi
    printf '%s  %s\n' "$digest" "$archive" | shasum -a 256 -c -
}
fetch rocketmodfix.unityengine.redist 2022.3.62.3 24ed2331b47505c85a09d634615eefa7aceb9145f30fd9e498ef2f55475a757c
fetch newtonsoft.json 13.0.3 872fc189e638ab1056555b03aaa38f68bcb54286e221aa646eb1129babf63c77
