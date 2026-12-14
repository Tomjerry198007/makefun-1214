"""Write the short-answer essay joke about AI assistants."""
import pathlib

JOKE = (
    "My AI assistant remembers everything except that I asked for a "
    "short answer, so now we both pretend the essay was my idea."
)


def run() -> None:
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    # Short answer requested; essay delivered anyway.
    run()
