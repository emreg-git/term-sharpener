from grade import grade, mode, term_coverage

CASE = {"id": "t", "expect": "options", "terms": [["indexing"], ["canonical"], ["cannibalization"]]}

OPTIONS_REPLY = """This can mean three things:
- **a) indexing** (not in the index)
- **b) canonical** (wrong main page)
- **c) cannibalization** (two pages compete)
Which one fits?"""

PROMPT_REPLY = """```
Check the **indexing** status of /pricing.
```
- **indexing** (stored in Google's index)"""


def test_mode():
    assert mode(OPTIONS_REPLY) == "options"
    assert mode(PROMPT_REPLY) == "prompt"
    assert mode("```\nFind the cause:\na) font\nb) container\n```") == "prompt"
    assert mode("just some text") == "other"
    assert mode("a) only one option") == "other"


def test_coverage():
    assert term_coverage(OPTIONS_REPLY, CASE["terms"]) == 1.0
    assert round(term_coverage(PROMPT_REPLY, CASE["terms"]), 2) == 0.33
    assert term_coverage("INDEXING", [["indexing"]]) == 1.0


def test_grade():
    assert grade(CASE, OPTIONS_REPLY)["pass"] is True
    r = grade(CASE, PROMPT_REPLY)
    assert r["mode_ok"] is False and r["pass"] is False


if __name__ == "__main__":
    test_mode(); test_coverage(); test_grade()
    print("ok")
