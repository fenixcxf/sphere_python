from os import rename
from sys import argv
from glob import glob
from os.path import join, isdir

def find_plt(src):
    return sorted(list(glob(join(src, "plt*"))))

def has_target(src, target):
    return isdir(join(src, target))

def rename_target(src, target, dest):
    rename(join(src, target), join(src, dest))

if __name__=="__main__":

    if argv[2] == "to-pv":
        target = "immbdy_markers"
        dest   = "particles"
    elif argv[2] == "to-yt":
        target = "particles"
        dest   = "immbdy_markers"
    else:
        print("argv[2] must be either `to-pv` or `to-yt`")
        exit(1)

    plt_files = find_plt(argv[1])
    for f in plt_files:
        valid = has_target(f, target)
        if not valid:
            continue
        rename_target(f, target, dest)
        print(f"In {f=} renamed {target=} to {dest=}")
