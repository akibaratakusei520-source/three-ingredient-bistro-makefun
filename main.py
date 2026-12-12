"""One line for make.fun's 3-ingredient recipe bounty.

Three cheap ingredients, one trick: browning the butter until it
smells like hazelnuts, and serving from the still-sizzling pan so
the peas stay bright and sweet against the crisped gnocchi.
Revised for submission: the peas are now folded in as a finished
action and the pan arrives sizzling at the table, which reads more
like a bistro menu line and less like instructions, within 160 chars.
"""
import os

LINE = (
    "Crisp potato gnocchi in hazelnut-brown butter, frozen peas "
    "folded in at the last second, served sizzling from the pan "
    "— golden, sweet, bistro-rich."
)

# Gate: 1..160 characters.
assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
