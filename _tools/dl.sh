#!/bin/bash
# usage: dl.sh <name> <url>  — downloads a Figma image into png/ and logs it
curl -sf -L -o "png/$1.png" "$2" && echo "$(date -u +%F) $1 $2" >> calls.txt && echo "ok $1"
