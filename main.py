"""Write the same-face image formula entry (998 chars, gate 1-1000)."""

import os

ENTRY = """Paste locks unchanged; edit [slots] only.
FACE Lina Park, 34: long oval, soft-square jaw, brown eyes one eye-width apart, hooded lids, straight low brows, narrow nose, nostrils=inner eye corners, fuller lower lip, mouth narrower than nose wings, mole under left eye, faint chin cleft, black centre-part hair to collarbone, skin #E8C39A.
STYLE flat gouache, dry grain, no outline: #22303C #B5542D #D9A441 #7D8C6F #F2E8D5; shadows one flat tone.
LIGHT 3000K key upper-left 45°, hard shadow right; mint rim #A8C8BC right cheek; ground 2 stops darker; one key only.
TEMPLATE [FACE][STYLE][LIGHT]+ [standing, weight left]+[rust coat]+[scene]+[50mm waist-up, eye level]. Negative: new mole, blue eyes, photoreal skin, extra fingers.
SCENES 1 tram platform, wet hem, ticket. 2 bakery, flour sleeve, reaching loaf. 3 night ferry rail, loose scarf.
CHECK: mole left, eye gap=1 width, mouth<nose, no off-palette, shadow right, rim right, 5 fingers/hand, centre part. Fail: seed+1 only. New person: swap FACE."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
