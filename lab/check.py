"""Check only the synthetic Gramps 6.0.8 export produced by trial.sh."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
ged = (root / "out.ged").read_text(encoding="utf-8-sig")
present = (root / "media/portrait.png").is_file()
assert len(re.findall(r"^0 @\S+@ INDI$", ged, re.M)) == 2
for field in ("Zoë /Orchard/", "Eli /Orchard/", "DATE ABT 1902", "PLAC Example Bay",
              "PAGE Folio 17", "TITL Imaginary parish register", "1 WIFE @", "1 CHIL @"):
    assert field in ged, field
for tag in ("_PHOTO_RIN TEST42", "_CUTOUT Y", "_POSITION 10 20 30 40"):
    assert not re.search(r"^\d+ " + tag, ged, re.M)
    assert re.search(r"^\d+ (?:CONT|CONC|NOTE) .*" + tag, ged, re.M)
path = Path(re.search(r"^1 FILE (.*portrait\.png)$", ged, re.M)[1])
assert path.is_file() == present
assert ("Could not import media/portrait.png" in ged) == (not present)
if present:
    assert path.read_bytes() == (root / "media/portrait.png").read_bytes()
print(f"PASS image present={present}, two people, family roles, citation, crop tags in notes only")
