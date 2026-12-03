def prompt_yes_no(prompt: str, default: bool | None = None) -> bool:
    """Prompt the user for a Y/N answer and return True for yes, False for no."""
    suffix = (
        " [Y/n]: "
        if default is True
        else " [y/N]: "
        if default is False
        else " [y/n]: "
    )

    while True:
        choice = input(prompt + suffix).strip().lower()

        if not choice and default is not None:
            return default
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False

        print("Invalid input. Please enter 'y' or 'n'.")
