import sys, importlib; sys.path.insert(0, ".")
import numpy as np
from PIL import Image
m = importlib.import_module(sys.argv[1]); Z = m.Szene()
for a in sys.argv[3:]:
    ta = float(a); A = Image.fromarray(Z.frame(ta - Z.A0)).resize((960, 540), Image.LANCZOS); B = Image.fromarray(Z.frame(ta + 0.5 - Z.A0)).resize((960, 540), Image.LANCZOS)
    d = np.abs(np.asarray(A, np.int16) - np.asarray(B, np.int16)).max(2); h = np.clip(d * 6, 0, 255).astype(np.uint8)
    o = Image.new("RGB", (1920, 540)); o.paste(A, (0, 0)); o.paste(Image.merge("RGB", [Image.fromarray(h)] * 3), (960, 0)); o.save("%s/%s_%s.jpg" % (sys.argv[2], sys.argv[1], a), quality=85)
