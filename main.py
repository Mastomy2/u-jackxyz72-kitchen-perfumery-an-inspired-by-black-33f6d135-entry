import os

TEXT = """Inspired-by Black Opium (30 g beginner eau de toilette)

Weigh on a 0.1 g scale; absolutes below are 10% in DPG, the rest neat:
ethyl vanillin (vanilla) 0.6 g; black coffee absolute 0.9 g; jasmine absolute 0.6 g; orange blossom absolute 0.6 g; pear ester (ethyl decadienoate) 0.3 g; pink pepper oil 0.1 g; patchouli oil 0.2 g; cedarwood oil 0.4 g; perfumer's alcohol (190-proof ethanol) 26.3 g.

Method: stir the ethyl vanillin into the alcohol in a glass beaker until dissolved. Add patchouli, cedarwood and coffee, then jasmine and orange blossom, then pear and pink pepper, stirring after each group. Funnel into a dark glass spray bottle, cap, shake, label with date and ingredients.

Macerate 2 weeks in a cool, dark cupboard, shaking daily the first week, then cure 1 week undisturbed. Coffee-filter only if cloudy.

Safety: patch-test one spray inside the elbow; wait 24 hours, stop if red or itchy. Follow supplier IFRA limits, avoid eyes/broken skin, keep from flames."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
