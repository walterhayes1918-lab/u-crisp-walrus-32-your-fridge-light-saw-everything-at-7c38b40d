import os
line = "I saw you eat the cold lasagna at 3:04 a.m. 'just checking it hadn't spoiled' — blame the cat at breakfast; she still can't hold a fork."
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w") as f:
    f.write(line + "\n")
