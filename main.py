# Houseplant one-liner, draft 4: final polish, keep under 160 chars
import os

LINE = (
    "Water me or don't. The windowsill and I have made our peace, "
    "and the dust keeps better company than your promises."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
