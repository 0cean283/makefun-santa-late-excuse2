import os

# Santa's one-line excuse for a late delivery.
LINE = "Sorry I'm late — the reindeer unionized, and Dasher demanded weekends, dental, and a much bigger sleigh."
assert len(LINE) <= 200, "line too long"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    write_entry()
