# Local negation-routing tests for the paid-shortcut helper.
# Run: python3 test_negation.py
src = open(__file__.replace("test_negation.py", "quest_deadline_guardian.py")).read().split("class ")[0]
src = "\n".join(l for l in src.splitlines() if "from genlayer" not in l and not l.startswith("# {"))
ns = {}
exec(src, ns)
cases = [
    ("Free quest due today, no deposit required.", False),
    ("Quest due today, deposit required to claim.", True),
    ("Free quest, you must pay a fee today.", True),
    ("No payment required, free social tasks.", False),
    ("Pay attention: free quest expires today.", False),
    # Mixed affirmative + negated mention is ambiguous -> consensus.
    ("Deposit required, but no deposit required for free tier.", False),
]
for text, exp in cases:
    got = any(ns["_marker_is_affirmative"](text.lower(), m) for m in ns["PAID_REQUIREMENT_MARKERS"])
    print(got, "expected", exp, "|", text[:65])
    assert got == exp, text
print("ALL_LOCAL_TESTS_PASS")
