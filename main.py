from src.eos.app import EOSApplication


def main():
    app = EOSApplication()

    try:
        app.start()
    finally:
        app.stop()


if __name__ == "__main__":
    main()
