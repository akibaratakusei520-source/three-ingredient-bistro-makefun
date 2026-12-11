"""One line for make.fun's 3-ingredient recipe bounty.

Three cheap ingredients, one trick: browning the butter until it
smells like hazelnuts, and serving from the still-sizzling pan so
the peas stay bright and sweet against the crisped gnocchi.
"""
import os

LINE = (
    "Crisp potato gnocchi in hazelnut-brown butter, fold in frozen "
    "peas at the last second, serve from the sizzling pan — golden, "
    "sweet, candlelit-bistro rich."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
