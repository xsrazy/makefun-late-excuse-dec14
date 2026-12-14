import os


ENTRY = "I'm running late; I picked up the wrong tote bag and only noticed when someone else's lunch started leaking through it."


def main():
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)

    with open(output_file, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
