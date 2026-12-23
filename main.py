"""One-Line Cheeseburger Recipe.

A McDonald's-style cheeseburger compressed into a single line
of at most 160 characters: thin seared patty, American cheese,
diced onion, pickles, ketchup and mustard, soft toasted bun.
"""


def cheeseburger_line() -> str:
    """Return the one-line cheeseburger recipe."""
    return "Smash a thin salted beef patty crisp-edged & juicy, drape molten American cheese, add diced onion, tangy pickles, ketchup & mustard in a pillowy toasted bun."


def main() -> None:
    """Print the one-line recipe."""
    print(cheeseburger_line())


if __name__ == "__main__":
    main()
