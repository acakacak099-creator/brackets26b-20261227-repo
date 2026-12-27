import os

# Keep only the six bracket bytes and LF; every other byte is ignored
# entirely by the brief, wherever it stands.
_KEEP = bytes.maketrans(b"", b"")
_DELETE = bytes(b for b in range(256) if b not in b"()[]{}" and b != 10)
_CLOSE_FOR = {40: 41, 91: 93, 123: 125}  # ( [ { -> ) ] }


def balanced(brackets):
    stack = []
    push = stack.append
    pop = stack.pop
    close_for = _CLOSE_FOR.get
    for b in brackets:
        want = close_for(b)
        if want is not None:
            push(want)
        elif stack and stack[-1] == b:
            pop()
        else:
            return False
    return not stack


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in sorted(os.listdir(in_dir)):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    if not data:
        lines = []
    else:
        stripped = data.translate(_KEEP, _DELETE)
        lines = stripped.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()  # the LF ending the last line, not an extra line
    out = [b"true" if balanced(line) else b"false" for line in lines]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "wb") as fh:
        if out:
            fh.write(b"\n".join(out) + b"\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
