"""Battery at 12 percent — one-line entry."""

# The flashlight stays on, apparently.
ENTRY = "I'm at 12 percent because you ignored me at 20, negotiated at 15, and now expect a miracle with the flashlight on."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
