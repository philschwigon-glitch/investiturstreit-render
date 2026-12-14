import sys, importlib
sys.path.insert(0, ".")
from PIL import Image
m = importlib.import_module(sys.argv[1]); Z = m.Szene()
for a in sys.argv[3:]:
    ta = float(a); Image.fromarray(Z.frame(ta - Z.A0)).resize((960, 540), Image.LANCZOS).save("%s/%s_%s.jpg" % (sys.argv[2], sys.argv[1], a), quality=88)
