from slugify import slugify


def test_basic():
    assert slugify("Hello World") == "hello-world"


def test_accents():
    assert slugify("Canción Española") == "cancion-espanola"


def test_punctuation():
    assert slugify("Wait... what?!") == "wait-what"


def test_strips_edges():
    assert slugify("  --Hello--  ") == "hello"


def test_numbers():
    assert slugify("Python 3.12 Release") == "python-3-12-release"
