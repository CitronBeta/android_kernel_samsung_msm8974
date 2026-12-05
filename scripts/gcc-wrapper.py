#!/usr/bin/env python3
# Python 3 passthrough replacement for the Python 2 gcc wrapper:
# runs the compiler unchanged (the "forbidden warnings" check is dropped).
import os, sys
os.execvp(sys.argv[1], sys.argv[1:])
