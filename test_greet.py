from greet import greet


def test_greet_base():
    assert greet("Mondo") == "Ciao, Mondo!"


def test_greet_nome():
    assert greet("Alice") == "Ciao, Alice!"
