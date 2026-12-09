#!/usr/bin/env python3
"""Deterministic generator for the Madam Moiselle-inspired DIY EDP recipe."""

from pathlib import Path
import sys

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280

TITLE = "Madam Moiselle DIY."
CARRIER_STEP = "Mix 12ml 95% ethanol + drops:"

PYRAMID = (
    (
        "Top",
        (
            ("orange", 5),
            ("mandarin", 4),
            ("FCF bergamot", 5),
            ("orange blossom", 2),
        ),
    ),
    (
        "Heart",
        (
            ("Turkish rose", 9),
            ("jasmine", 7),
            ("ylang ylang", 5),
            ("mimosa", 3),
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

MACERATION_STEP = "Age dark 4wk."
SAFETY_NOTE = "Patch-test; flammable."

CARRIER_ML = 12.0
DROPS_PER_ML = 20.0
IFRA_OPOPONAX_MAX_SHARE = 0.0043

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
    """Verify 20% EDP concentration and IFRA Category 4 opoponax safety cap."""
    total_drops = sum(drops for _, notes in PYRAMID for _, drops in notes)
    oil_ml = total_drops / DROPS_PER_ML
    batch_ml = CARRIER_ML + oil_ml
    edp_ratio = oil_ml / batch_ml
    if not (0.15 <= edp_ratio <= 0.20):
        raise ValueError(f"EDP concentration {edp_ratio:.3f} outside 15%-20%")

    opoponax_drops = sum(
        drops for _, notes in PYRAMID for name, drops in notes if name == "opoponax"
    )
    opoponax_share = (opoponax_drops / DROPS_PER_ML) / batch_ml
    if opoponax_share > IFRA_OPOPONAX_MAX_SHARE:
        raise ValueError(
            f"Opoponax share {opoponax_share:.4f} exceeds IFRA cap {IFRA_OPOPONAX_MAX_SHARE}"
        )


def build_recipe() -> str:
    """Assemble the deterministic 20% EDP recipe text from the structured pyramid."""
    validate_formulation()
    tiers = []
    for tier_name, notes in PYRAMID:
        items = ", ".join(f"{name} {drops}" for name, drops in notes)
        tiers.append(f"{tier_name} {items}")
    pyramid_clause = "; ".join(tiers) + "."
    return f"{TITLE} {CARRIER_STEP} {pyramid_clause} {MACERATION_STEP} {SAFETY_NOTE}"


def validate_entry(text: str) -> bytes:
    """Enforce make.fun gate rules: non-whitespace pure ASCII UTF-8, 1..280 chars."""
    if not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only")
    if not text.isascii():
        raise ValueError("Entry text must be pure 7-bit ASCII for optimal byte size")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line with no trailing newline")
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
