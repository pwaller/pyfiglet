from pyfiglet import Figlet


def test_missing_character_prevents_smushing():
    figlet = Figlet(font="pyfiglet/fonts-contrib/3d-ascii")

    normal = figlet.renderText("aa").splitlines()[0].strip()
    missing = figlet.renderText("a'a").splitlines()[0].strip()

    assert len(missing) == len(normal) + 1