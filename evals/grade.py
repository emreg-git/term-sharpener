"""Grade one response against one eval case. No model calls."""
import re

CODE_BLOCK = re.compile(r"```.*?```", re.DOTALL)
OPTION_LINE = re.compile(r"^[\s>*\-]*\**\s*\(?([a-cA-C])[\).]\s", re.MULTILINE)


def mode(text):
    """'options' if the reply lists at least two a)/b)/c) options, else 'prompt' if it has a code block.

    Lists inside a code block belong to the prompt (e.g. causes to check), so they don't count as options.
    """
    letters = {m.lower() for m in OPTION_LINE.findall(CODE_BLOCK.sub("", text))}
    if len(letters) >= 2:
        return "options"
    if "```" in text:
        return "prompt"
    return "other"


def term_coverage(text, groups):
    """Share of term groups with at least one variant present (case-insensitive substring)."""
    low = text.lower()
    hit = sum(1 for g in groups if any(v.lower() in low for v in g))
    return hit / len(groups) if groups else 1.0


def grade(case, text):
    m = mode(text)
    cov = term_coverage(text, case["terms"])
    return {
        "id": case["id"],
        "mode": m,
        "mode_ok": m == case["expect"],
        "coverage": round(cov, 2),
        "pass": m == case["expect"] and cov >= 0.5,
    }
