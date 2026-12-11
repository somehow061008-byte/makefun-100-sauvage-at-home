# This script writes the Sauvage at Home DIY perfume recipe to /output/entry.txt.
import os

ENTRY_TEXT = """Sauvage at Home — Inspired-By DIY Eau de Toilette (30 ml)
Top: Calabrian bergamot 10 drops, pink pepper 3, Sichuan pepper 2. Heart: lavender 6, star anise 2, nutmeg 2. Base: ambroxan 4, vanilla absolute 3, cedarwood 3, vetiver 2.
1. Blend the oils into 18 ml perfumer's alcohol in a dark glass bottle.
2. Macerate 4 weeks in a cool dark place, shaking gently once a week.
3. Add 9 ml distilled water, rest 48 hours before use.
Safety: patch-test on the inner arm first; bergamot is phototoxic — keep sprayed skin out of sun for 12 hours; alcohol is flammable — mix away from flames and ventilate well; do not use on broken skin; store away from children and pets; stop if irritation occurs."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
