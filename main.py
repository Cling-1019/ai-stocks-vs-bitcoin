import os

# AI stocks over Bitcoin: cash flows beat scarcity stories. One line, at most 180 characters.
LINE = 'AI stocks beat Bitcoin over the next year: earnings compound while scarcity just sits there hoping the next buyer feels poetic about it.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
