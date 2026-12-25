from app.seeds import accounts, menu


def main() -> None:
    menu.run()
    accounts.run()


if __name__ == "__main__":
    main()