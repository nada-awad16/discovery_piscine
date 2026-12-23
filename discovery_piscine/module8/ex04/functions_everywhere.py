#!/usr/bin/env python3
import sys

def shrink(word):
    print(word[:8])


def enlarge(word):
    while len(word) < 8:
        word += "Z"
    print(word)


if len(sys.argv) == 1:
    print("none")
else:
    for word in sys.argv[1:]:
        if len(word) > 8:
            shrink(word)
        elif len(word) < 8:
            enlarge(word)
        else:
            print(word)