#!/bin/sh
set -eu
check_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
export DOTNET_CLI_HOME="$check_dir/.home"
export NUGET_PACKAGES="$check_dir/.nuget"
export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
exec "$HOME/.dotnet/dotnet" build "$check_dir/HBenchCheck.csproj" "$@"
