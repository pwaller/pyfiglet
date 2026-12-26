from pyfiglet import Figlet, FigletFont


def test_extended_font_character_codes(tmp_path):
    font_path = tmp_path / "tagged.flf"
    font_path.write_text(
        "flf2a$ 1 1 3 -1 0 0 0 5\n"
        + "A@@\n" * 102  # Required ASCII and German glyphs.
        + "169 decimal\nD@@\n"
        + "0252\toctal\nO@@\n"
        + "0X00AB hex\nH@@\n"
        + "-012 negative octal\nN@@\n"
        + "-0x3 negative hex\nM@@\n",
        encoding="utf-8",
    )

    figlet = Figlet(font=str(font_path.with_suffix("")))
    assert figlet.renderText("©ª«") == "DOH\n"
    assert figlet.Font.chars[-10] == ["N"]
    assert figlet.Font.chars[-3] == ["M"]


def test_bundled_font_preserves_decimal_tagged_characters():
    assert 161 in FigletFont("big").chars
