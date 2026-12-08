from spoken import misheard, spoken_words, word_errors


def test_words_are_lowercase_without_punctuation_or_hyphens() -> None:
    assert spoken_words("Each row's term, flies in.") == ["each", "rows", "term", "flies", "in"]


def test_a_number_is_one_token_however_it_is_written() -> None:
    assert spoken_words("worth three and a half") == spoken_words("worth 3.5") == ["worth", "#"]
    assert (
        spoken_words("twenty-five and a half over six") == spoken_words("25.5 over 6") == ["#", "over", "#"]
    )
    assert spoken_words("pay up to four pounds twenty-five") == spoken_words("pay up to £4.25")
    assert spoken_words("ten thousand rolls") == spoken_words("10,000 rolls") == ["#", "rolls"]
    assert spoken_words("one sixth per row") == spoken_words("1/6 per row") == ["#", "per", "row"]


def test_spelled_out_letters_join() -> None:
    assert spoken_words("V k minus one") == spoken_words("VK minus 1") == ["vk", "minus", "#"]


def test_sound_alike_words_match() -> None:
    assert spoken_words("one roll left") == spoken_words("one role left")


def test_word_errors_count_substitutions_insertions_and_deletions() -> None:
    assert word_errors("a b c d", "a b c d") == 0
    assert word_errors("a b c d", "a x c d") == 1
    assert word_errors("a b c d", "a b d") == 1
    assert word_errors("a b c d", "a b c d e") == 1


def test_a_clean_clip_passes_even_with_one_recogniser_slip() -> None:
    assert not misheard("The tops add to twenty-one.", "The tops add to 21.")
    line = "Now add them: each row's term flies into one sum."
    assert not misheard(line, "Now add them. Each rose term flies into one sum.")


def test_garbled_or_skipped_words_fail() -> None:
    assert misheard(
        "Twenty-eight over six: about four point six seven.", "Twenty-eight over sex, about for dot."
    )
    assert misheard("Roll a four, five or six and you keep it.", "Roll a four and keep it.")
