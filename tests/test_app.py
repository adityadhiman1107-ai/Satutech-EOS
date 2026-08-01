from eos.app import EOSApplication


def test_application_creation():
    app = EOSApplication()

    assert app is not None
    assert app.config is None


def test_application_start():
    app = EOSApplication()

    app.start()

    assert app.config is not None


def test_application_stop():
    app = EOSApplication()

    app.start()
    app.stop()

    assert app.config is not None
