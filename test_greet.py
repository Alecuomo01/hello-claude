from greet import greet, greet_upper


def test_greet_base():
    assert greet("Mondo") == "Ciao, Mondo!"


def test_greet_nome():
    assert greet("Alice") == "Ciao, Alice!"


def test_greet_upper():
    assert greet_upper("alice") == "Ciao, ALICE!"
