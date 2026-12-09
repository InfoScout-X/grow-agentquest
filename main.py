# AgentQuest growth entry: Bring a Friend badge, streak not one-off. Revised in two passes.
TEXT = "Let every holder mint a free 'Bring a Friend' badge that only unlocks when their invitee mints a badge and checks in three days straight, so each new minter starts a streak instead of a one-off claim."


def main():
    print(TEXT)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
