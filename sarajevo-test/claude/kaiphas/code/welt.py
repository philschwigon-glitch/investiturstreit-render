"""Eine Bodenfunktion fuer alles (Regie T1.2). Vorlaeufig: der Hof liegt auf z = 0; alles Weitere (Gelaende, Strassen, Treppen,
Hallenboeden, Wehrgang) kommt mit dem Weltmodul jerusalem.py dazu und wird HIER eingehaengt, damit jede Figur dieselbe Quelle nutzt."""
import numpy as np

SOHLE = 0.005          # Fusssohle liegt 5 mm ueber dem Boden

def boden_z(x, y):
    x = np.asarray(x, float); return np.zeros_like(x)
