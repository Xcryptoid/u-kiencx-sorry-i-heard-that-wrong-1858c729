import os
import shutil

# The copier stays deliberately plain: the joke lives entirely in
# entry.txt, so this program only has to deliver those exact bytes
# to the output directory, nothing more, nothing clever.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.txt"),
                    os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
