#!/bin/bash
set -eu
timeout 180 /usr/bin/python3 office.py "$@"
