from pathlib import Path

FORMULA_PART = (
    "INSPIRED-BY J'ADORE (kitchen perfumery, beginner). Not affiliated; built on the public pear-melon top, jasmine-tuberose heart and musk-vanilla base.\n"
    "You need: 30ml spray bottle, perfumer's alcohol, small scale, coffee filters.\n"
    "Concentrate, 6g: jasmine absolute 1.2g, tuberose absolute 0.9g, rose absolute 0.6g, pear accord 0.6g, bergamot oil 0.6g, melon accord 0.3g, peach accord 0.3g, mandarin oil 0.3g, magnolia oil 0.3g, musk accord 0.3g, vanilla absolute 0.3g."
)

PROCESS_AND_SAFETY_PART = (
    "Steps: 1) Weigh base first (musk, vanilla), then heart florals, then top fruits and citrus. 2) Add 24g alcohol (20%), shake, cap, label with the date. 3) Macerate 3 weeks in a dark cupboard, shaking every few days. 4) Chill overnight, filter if cloudy, rest 48h.\n"
    "Safety: patch-test on the inner elbow for 24h; keep off broken skin, away from flame; stop if irritation occurs. Personal use only."
)

ENTRY = "\n".join((FORMULA_PART, PROCESS_AND_SAFETY_PART))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
