#!/usr/bin/env python3
"""Deterministic generator for the Madam Moiselle-inspired DIY EDP recipe."""

from pathlib import Path
import sys

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280

TITLE = "Madam Moiselle DIY:"
CARRIER_STEP = "15ml 95% ethanol + oil drops"

PYRAMID = (
    (
        "Top",
        (
            ("orange", 5),
            ("mandarin", 3),
            ("FCF bergamot", 5),
            ("orange blossom", 2),
        ),
    ),
    (
        "Heart",
        (
            ("Turkish rose", 9),
            ("jasmine", 2),
            ("ylang ylang", 2),
            ("mimosa", 2),
        ),
    ),
    (
        "Base",
        (
            ("patchouli", 8),
            ("white musk", 5),
            ("vanilla", 3),
            ("vetiver", 2),
            ("tonka", 1),
            ("opoponax", 1),
        ),
    ),
)

METHOD_AND_SAFETY = "Mix, age dark 4wk; patch-test, flammable."

CARRIER_ML = 15.0
DROPS_PER_ML = 20.0
IFRA_CAT4_MAX_SHARES = {
    "jasmine": 0.0060,
    "ylang ylang": 0.0073,
    "opoponax": 0.0043,
}

REQUIRED_PUBLIC_NOTES = (
    "orange",
    "mandarin",
    "bergamot",
    "orange blossom",
    "turkish rose",
    "jasmine",
    "ylang ylang",
    "mimosa",
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
)


def validate_formulation() -> None:
    """Verify EDP concentration (~14.3%) and IFRA 51st Cat 4 dermal caps."""
    total_drops = sum(drops for _, notes in PYRAMID for _, drops in notes)
    oil_ml = total_drops / DROPS_PER_ML
    batch_ml = CARRIER_ML + oil_ml
    edp_ratio = oil_ml / batch_ml
    if not (0.14 <= edp_ratio <= 0.20):
        raise ValueError(f"EDP concentration {edp_ratio:.3f} outside 14%-20%")

    for note_name, max_share in IFRA_CAT4_MAX_SHARES.items():
        drops = sum(
            d for _, notes in PYRAMID for name, d in notes if name == note_name
        )
        share = (drops / DROPS_PER_ML) / batch_ml
        if share > max_share:
            raise ValueError(
                f"{note_name} share {share:.4f} exceeds IFRA Cat 4 cap {max_share}"
            )


def build_recipe() -> str:
    """Assemble the deterministic 5-line recipe card from the structured pyramid."""
    validate_formulation()
    lines = [f"{TITLE} {CARRIER_STEP}"]
    for tier_name, notes in PYRAMID:
        items = ", ".join(f"{name} {drops}" for name, drops in notes)
        lines.append(f"{tier_name} {items}")
    lines.append(METHOD_AND_SAFETY)
    return "\n".join(lines)


def validate_entry(text: str) -> bytes:
    """Enforce make.fun gate rules: non-whitespace pure ASCII UTF-8, 1..280 chars."""
    if not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("Entry text must have no leading or trailing whitespace/newline")
    if not text.isascii():
        raise ValueError("Entry text must be pure 7-bit ASCII for optimal byte size")
    if "\r" in text:
        raise ValueError("Entry text must use LF line endings only")
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS) or len(encoded) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} chars / {len(encoded)} bytes > {MAX_CHARS}")
    lowered = text.lower()
    missing = [note for note in REQUIRED_PUBLIC_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"Missing required public notes: {missing}")
    return encoded


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT_PATH
    recipe = build_recipe()
    encoded = validate_entry(recipe)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)


if __name__ == "__main__":
    main()
