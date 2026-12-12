import os

LINE = (
    "It works on my machine because my mum was my only QA and she clicks "
    "once, slowly, like I taught her; the CEO double-clicked at 9:02 and "
    "got charged twice on the big screen."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
