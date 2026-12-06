"""Hot take entry: the agent that pages you about its own bug."""

from pathlib import Path

TEXT = "Your coding agent will page you at 3 a.m. about the bug it wrote at 3 p.m."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
        if not 1 <= len(TEXT) <= 199:
            raise ValueError("entry text must be 1 to 199 characters")
        print(f"Wrote {len(TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()

