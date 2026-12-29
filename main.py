# Balanced brackets checker: one lowercase true/false verdict per input line.
import os

PAIRS = {40: 41, 91: 93, 123: 125}
CLOSERS = {41, 93, 125}
KEEP = b"()[]{}"
DELETE = bytes(b for b in range(256) if b not in KEEP and b != 10)


def balanced(line):
    stack = []
    for b in line:
        if b in PAIRS:
            stack.append(PAIRS[b])
        elif b in CLOSERS:
            if not stack or stack.pop() != b:
                return False
    return not stack


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    if not names:
        return
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    lines = data.translate(None, DELETE).split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = ["true" if balanced(line) else "false" for line in lines]
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
