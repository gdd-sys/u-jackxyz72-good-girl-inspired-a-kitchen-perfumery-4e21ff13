#!/usr/bin/env python3
"""Write a beginner DIY perfume entry inspired by Good Girl's public notes.

Original inspired-by interpretation (not a clone, not the commercial
formula): a 30.00 g batch at 15% fragrance in perfumer's alcohol, using
only the public notes almond, coffee, tuberose, jasmine sambac, tonka
bean, cacao and vanilla. Every gram amount is parsed back out of the
entry text and verified before writing, so text and maths cannot drift.
"""

import re
from decimal import Decimal
from pathlib import Path

ENTRY = """Good Girl-inspired, not a clone: 30.00g batch, 15% fragrance.
Arc: almond/coffee to white flowers to cacao/tonka/vanilla.
Weigh in amber glass:
25.50g perfumer's alcohol (carrier)
0.60g bitter almond oil (top: almond)
0.60g coffee CO2 extract (top: coffee)
0.75g tuberose absolute (heart: tuberose)
0.60g jasmine sambac absolute (heart: jasmine sambac)
0.45g cacao absolute (base: cacao)
0.60g tonka bean absolute (base: tonka bean)
0.90g vanilla absolute (base: vanilla)
Total 30.00g; fragrance 4.50g.
Method: On a 0.01g scale, add alcohol, then base, heart, top. Swirl, never heat/flame, until dissolved; absolutes may need rest. Cap, label/date, macerate cool/dark 3 weeks, shake daily week 1. Rest 48h, paper-filter if cloudy, bottle, cure 1 more week.
Safety: Patch-test 1 spray inner elbow, wait 24h; stop if irritated. Check IFRA limits/allergens; never exceed supplier/IFRA maxima. Avoid eyes/broken skin; keep from children/pets; not edible. Flammable. Start 1 spray; do not strengthen."""

OUTPUT_PATH = Path("/output/entry.txt")

# Expected formula, in entry order: (material, grams, role).
EXPECTED = [
    ("perfumer's alcohol", Decimal("25.50"), "carrier"),
    ("bitter almond oil", Decimal("0.60"), "top: almond"),
    ("coffee CO2 extract", Decimal("0.60"), "top: coffee"),
    ("tuberose absolute", Decimal("0.75"), "heart: tuberose"),
    ("jasmine sambac absolute", Decimal("0.60"), "heart: jasmine sambac"),
    ("cacao absolute", Decimal("0.45"), "base: cacao"),
    ("tonka bean absolute", Decimal("0.60"), "base: tonka bean"),
    ("vanilla absolute", Decimal("0.90"), "base: vanilla"),
]

REQUIRED_PHRASES = [
    "not a clone",
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
    "amber glass",
    "0.01g scale",
    "base, heart, top",
    "never heat/flame",
    "macerate cool/dark 3 weeks",
    "Rest 48h",
    "cure 1 more week",
    "Patch-test",
    "wait 24h",
    "IFRA",
    "allergens",
    "eyes/broken skin",
    "not edible",
    "Flammable",
    "do not strengthen",
]


def parse_grams(entry: str) -> list[Decimal]:
    """Extract the leading gram amount from each ingredient line."""
    return [Decimal(m) for m in re.findall(r"^(\d+\.\d{2})g ", entry, re.MULTILINE)]


def verify(entry: str) -> dict:
    # Negative controls: the verifier must reject drifted copies.
    for bad in (entry.replace("0.90g vanilla", "0.99g vanilla"),
                entry.replace("Patch-test", "Patch test")):
        try:
            _verify_once(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError("negative control was not rejected")
    return _verify_once(entry)


def _verify_once(entry: str) -> dict:
    grams = parse_grams(entry)
    expected_grams = [amount for _, amount, _ in EXPECTED]
    assert grams == expected_grams, f"ingredient grams {grams} != {expected_grams}"

    total = sum(grams, Decimal("0"))
    alcohol = grams[0]
    fragrance = total - alcohol
    assert total == Decimal("30.00"), f"total {total}g != 30.00g"
    assert fragrance == Decimal("4.50"), f"fragrance {fragrance}g != 4.50g"

    fragrance_pct = fragrance / total * 100
    alcohol_pct = alcohol / total * 100
    assert fragrance_pct == Decimal("15"), f"fragrance {fragrance_pct}% != 15%"
    assert alcohol_pct == Decimal("85"), f"alcohol {alcohol_pct}% != 85%"

    shares = [(name, amount, amount / total * 100) for name, amount, _ in EXPECTED]
    assert sum(share for _, _, share in shares) == Decimal("100")

    assert 950 <= len(entry) <= 999, f"entry is {len(entry)} chars, want 950-999"
    for phrase in REQUIRED_PHRASES:
        assert phrase in entry, f"missing required phrase: {phrase!r}"

    return {
        "chars": len(entry),
        "total_g": total,
        "fragrance_g": fragrance,
        "fragrance_pct": fragrance_pct,
        "alcohol_pct": alcohol_pct,
        "shares": shares,
    }


def main() -> None:
    stats = verify(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")

    readback = OUTPUT_PATH.read_text(encoding="utf-8")
    assert readback == ENTRY + "\n", "readback does not match entry"
    assert 1 <= len(readback) <= 1000, f"file is {len(readback)} chars, want 1-1000"
    readback.encode("utf-8")  # UTF-8 encodable

    print(f"Wrote {OUTPUT_PATH}")
    print(f"Entry: {stats['chars']} chars ({len(readback)} with trailing newline)")
    print(
        f"Batch: {stats['total_g']}g total = {stats['fragrance_g']}g fragrance "
        f"({stats['fragrance_pct']}%) + alcohol ({stats['alcohol_pct']}%)"
    )
    for name, amount, share in stats["shares"]:
        print(f"  {amount:>5}g  {share:>4.1f}%  {name}")
    print("All checks passed: gram sum, percentages, length, required notes/safety.")


if __name__ == "__main__":
    main()
