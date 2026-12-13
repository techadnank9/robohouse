#!/bin/sh
set -eu
check_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
source_dir="$check_dir/.deps/ml-agents"
revision=4649106d09088a6135397e0f8ed7015ec600834a
if [ ! -d "$source_dir/.git" ]; then
    mkdir -p "$check_dir/.deps"
    git clone --depth 1 --filter=blob:none --no-checkout --sparse \
        https://github.com/Unity-Technologies/ml-agents "$source_dir"
fi
if [ "$(git -C "$source_dir" rev-parse HEAD)" != "$revision" ] || \
   [ ! -f "$source_dir/com.unity.ml-agents/Runtime/Academy.cs" ]; then
    git -C "$source_dir" fetch --depth 1 origin "$revision"
    git -C "$source_dir" sparse-checkout set com.unity.ml-agents/Runtime
    git -C "$source_dir" checkout --detach "$revision"
fi
