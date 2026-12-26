#!/bin/bash
# csc.sh <options and sources>: the C# compiler of the installed .NET SDK
exec dotnet "$(ls -d "$(dirname "$(readlink -f "$(command -v dotnet)")")"/sdk/*/Roslyn/bincore/csc.dll | tail -1)" -nologo -deterministic -optimize "$@"
