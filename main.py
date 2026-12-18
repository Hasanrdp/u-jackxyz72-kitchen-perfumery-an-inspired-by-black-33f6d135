"""Write the Kitchen Perfumery recipe entry to /output/entry.txt."""

import hashlib
from pathlib import Path

EXPECTED_BYTES = 980
EXPECTED_SHA256 = "5104329c4036b8a5543e1003501ea1b5709e35df880be73abaad0fa4e9d57710"

TEXT = """Black Opium-inspired extrait, 25.0 g (about 18% concentrate)
Weigh on a 0.1 g scale into a 30 ml glass spray bottle:
Top: pear accord 0.6 g, pink pepper oil 0.2 g
Heart: coffee absolute 1.0 g, jasmine absolute 0.6 g, orange blossom absolute 0.6 g
Base: vanilla absolute 1.0 g, cedarwood oil 0.3 g, patchouli oil 0.2 g
Perfumer's alcohol (96%): 20.5 g (fragrance 4.5 g; total 25.0 g)
Pear and pink pepper open; coffee and white flowers centre; vanilla, cedar and patchouli dry down.
1. Add alcohol. Warm closed absolute vials 5 minutes in lukewarm water so they pour.
2. Add base, heart, then top. Swirl 30 seconds, cap, label/date, shake gently.
3. Macerate 4 weeks cool and dark, shaking every 2-3 days. Filter through a paper coffee filter if cloudy; cure 7 more days.
Safety: flammable; keep from flame. Stay within each supplier's IFRA skin limit, reducing any material over it. Patch-test 1 spray inside elbow, wait 24 hours; never on broken skin, stop if irritation occurs.
"""


def main() -> None:
    data = TEXT.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
