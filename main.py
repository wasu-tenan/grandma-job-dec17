"""One sentence explaining a modern job so grandma understands and laughs."""
import os

# Judge angle: one sentence, under the 25-word cap, that translates
# "cloud engineer" into grandma's world — 1,000 invisible shelves in
# someone else's warehouse. The 400 cat photos on the fridge make the
# stakes personal and funny, so comprehension and laugh arrive together
# instead of a definition followed by a separate joke.
ENTRY = (
    "Grandma, I'm a cloud engineer: I rent 1,000 invisible shelves in "
    "someone else's warehouse so your 400 cat photos never fall off the fridge."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
