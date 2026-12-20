import os
import sys


def main() -> None:
    sys.set_int_max_str_digits(0)
    data = None
    out_path = None
    try:
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
    except OSError:
        names = []
    if len(names) == 1:
        with open(os.path.join("/input", names[0]), "rb") as handle:
            data = handle.read()
        out_path = os.path.join("/output", names[0][:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()
    total = 0
    for token in data.split():
        value = int(token)
        if value % 2 == 0:
            total += value * value
    text = f"{total}\n"
    if out_path is None:
        sys.stdout.write(text)
    else:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="ascii") as handle:
            handle.write(text)
        os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
