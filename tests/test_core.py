from emojify import emojify, known_shortcodes


def test_single_replacement():
    assert emojify("good job :tada:") == "good job 🎉"


def test_multiple_replacements():
    result = emojify("go :rocket: go :fire:")
    assert "🚀" in result
    assert "🔥" in result


def test_unknown_shortcode_left_untouched():
    assert emojify("this is :notarealword:") == "this is :notarealword:"


def test_no_shortcodes():
    assert emojify("plain text") == "plain text"


def test_custom_map_override():
    result = emojify("hello :wave:", custom_map={"wave": "🙋"})
    assert result == "hello 🙋"


def test_custom_map_adds_new_word():
    result = emojify("nice :custom:", custom_map={"custom": "✨"})
    assert result == "nice ✨"


def test_known_shortcodes_returns_sorted_list():
    codes = known_shortcodes()
    assert "fire" in codes
    assert codes == sorted(codes)


def test_repeated_shortcode():
    assert emojify(":fire: :fire: :fire:") == "🔥 🔥 🔥"
