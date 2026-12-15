"""Fridge text at 3am: one dry, needy, observant line."""
import os

TEXT = "3:07 a.m. — Mara, I watched you eat your sister's labelled cheesecake standing up. Biscuit was asleep on me. He is innocent."


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    os.makedirs("./output", exist_ok=True)
    return "./output"


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
