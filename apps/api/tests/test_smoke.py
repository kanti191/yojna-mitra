import pydantic


def test_pydantic_installed():
    assert pydantic.VERSION.startswith("2.")
