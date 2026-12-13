import pytest
from pyjokes import get_joke, get_jokes, search_jokes
from pyjokes.exc import CategoryNotFoundError


def test_student_category_exists_in_english():
    jokes = get_jokes(language="en", category="student")
    assert len(jokes) >= 5
    assert get_joke(language="en", category="student") in jokes


def test_student_jokes_are_part_of_all():
    assert set(get_jokes("en", "student")) <= set(get_jokes("en", "all"))


def test_student_category_missing_in_other_language_raises():
    with pytest.raises(CategoryNotFoundError):
        get_joke(language="de", category="student")


def test_search_is_case_insensitive():
    results = search_jokes("DOCKER")
    assert results and all("docker" in j.lower() for j in results)


def test_search_respects_category():
    assert all(j in get_jokes("en", "chuck") for j in search_jokes("chuck", category="chuck"))


def test_search_no_match_returns_empty_list():
    assert search_jokes("zzz-no-such-word") == []


@pytest.mark.parametrize("bad", ["", "   ", None])
def test_search_rejects_empty_keyword(bad):
    with pytest.raises(ValueError):
        search_jokes(bad)
