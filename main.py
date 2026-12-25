#!/usr/bin/env python3
"""Copy the bundled wordless illustration to /output/entry.png (stdlib only)."""
import os, shutil
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else here
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)

if __name__ == "__main__":
    main()
