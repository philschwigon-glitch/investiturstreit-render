# Plan Schluss v3: 29:18,2–33:07,0 (Filmsekunden 1758,2–1987,0), Stand 17.12.

Neue Sprecherdatei v3: bis 1758,9 s gleich wie v2, danach neuer Text (`quellen/schluss-v3.txt`). Satzanfänge: `quellen/wortzeiten-v3-schluss.txt`;
Pausen nachgemessen (silencedetect −32 dB / 0,18 s). Letzte Sprache „But it's the plain truth“ 1983,80–~1985,0. Film endet 1987,0 (Schlussbild ~2 s, Abblende).
Regeln/Technik wie `quellen/plan-schluss.md` (keine Schnitte, Kamera ruhig, Schrift nur Worte des Sprechers oder Daten, Rot = Hass/Befehl,
Bernstein = das Menschliche/Brief, keine Gesichter, Kugelhände). Rückblicke über `code/rueck.py` (fremd.py, ohne deren Schrift; jede fremde Szene
wird je Prozess einmal geladen, alle ihre Standbilder werden dabei gemerkt).

## Szenen (Grenzen in Sprechpausen)
| Szene | A0 | DUR | Ende | Pause an der Grenze |
|---|---|---|---|---|
| `v_augenblicke` | 1758,2 | 79,5 | 1837,7 | 1837,22–1838,16 |
| `w_kain` | 1837,7 | 77,1 | 1914,8 | 1914,59–1915,13 |
| `x_schluss` | 1914,8 | 72,2 | 1987,0 | Sprache bis ~1985,0 |

Vast-Szenenliste (nur der Schluss): `v_augenblicke:79.5 w_kain:77.1 x_schluss:72.2` (Summe 228,8 s; 1758,2 + 228,8 = 1987,0).

## Satz → Bild
### v_augenblicke – „Der Hass war noch da“ und woher er kam
| Zeit | Satz | Bild |
|---|---|---|
| 1758,2 | (Pause) | der Brief im leeren Unterstand – Fortsetzung des letzten Bilds von u_schicksale (dieselbe Kamera `u_schicksale.brief_cam`) |
| 1759,21 / 1762,35 | This story usually gets told like this: for one day, people forgot their hatred. | Kopfzeile, Satz als Zitat im Takt |
| 1765,88 | That's not what any of their letters say. | das Zitat tritt grau zurück; „THEIR LETTERS“ in Bernstein, darunter die vier Schreiber (Wenzl · Zehmisch · Miles · Bairnsfather) |
| 1767,99 | Zehmisch gave his order five days after his own men had been attacked. | Rückblick m_heiligabend (Zehmisch schreibt den Befehl), kleine Zeitleiste 19 DEC (rot, Angriff) → 24 DEC (Bernstein, Befehl), Klammer „5 DAYS“ |
| 1773,32 | On Christmas morning, the first thing the men did was bury their dead. | Rückblick p_weihnachtstag lebend: Gräberreihen, beide Seiten begraben ihre Toten; Tafel 25 DECEMBER 1914 · CHRISTMAS MORNING |
| 1777,80 | And just a few hours earlier, Wenzl would have called the whole thing madness. | Rückblick q_messines (Nacht vor dem 26. 12., Wenzl hört davon), Wort „MADNESS“ rot |
| 1781,88 | The men he ended up standing with around that Christmas tree, he himself calls the most hated enemies. | Rückblick r_hand lebend: der Kreis um den Christbaum; Zitat „THE MOST HATED ENEMIES“ im Takt |
| 1789,24 | So the hatred was still there when they climbed out. | dasselbe Bild steht, Rand wird rot, Feindbild-Zeichen (wie im ganzen Film) „STILL THERE“ |
| 1792,58 | How had it gotten so big in the first place? | dunkler Grund, das Feindbild-Zeichen wächst Stufe für Stufe |
| 1795,57 | It wasn't just the newspapers, the ropes, and an order read out at one in the morning. | drei gerahmte Bilder auf ihr Wort: der Zeitungsausschnitt „Der Feind“ (zeitung.py, wie a_brief), Stricke (e_lechfeld), Befehl um 1 Uhr nachts (g_befehl) |
| 1800,83 / 1804,47 | Hatred, evil, can demand something from you. But it can't do it for you. | die Hände am Tisch (w_welt.Haende): ein roter Faden kommt an und bleibt vor den Händen liegen; die Hände tun nichts |
| 1806,59 | In the end, every single person always has a choice. | „A CHOICE“ über den Händen |
| 1810,51 | Do you give in to that feeling, or do you decide against it? | Rückblick q_messines (Wenzl an der Brustwehr, Standbild), zwei Worte: GIVE IN (rot) · DECIDE AGAINST IT (Bernstein) |
| 1814,11–1824,75 | If you let the bad feeling turn into a deed, you give it room. Shot after shot, day after day, until it takes hold. In the trench. And inside you. | Rückblick j_rache lebend: Schuss von drüben, hier wächst ein Kreuz, Schuss von hier, drüben eins, immer schneller, der rote Kreis schließt sich; Worte im Takt |
| 1825,50–1837,22 | The generals understood … never told the men what to feel. They ordered them to start shooting again. Because the deed pulls the feeling along behind it. | Westfront-Karte kühl, die Befehle als Papiere (28. 12. an R.I.R. 16, 29. 12. Heeresleitung – Wortlaut wie in t_befehle); „WHAT TO FEEL“ grau; Schema: THE DEED (rot) zieht THE FEELING hinter sich her |

### w_kain – „Es geht auch umgekehrt“ (Name bleibt, Inhalt neu)
| Zeit | Satz | Bild |
|---|---|---|
| 1838,15 | But it works the other way, too. | dasselbe Schema, die Richtung kehrt sich um, Bernstein |
| 1840,33–1852,19 | Good doesn't happen because you suddenly feel good. It happens the moment you use your choice … still against it. | die Hände: der rote Faden liegt in den Händen, wird nicht weitergereicht und wird Bernstein; „YOUR CHOICE“ |
| 1852,91 | Zehmisch didn't wait until he liked the enemy. | Rückblick m_heiligabend (Zehmisch schreibt „not a shot“) |
| 1855,96 | The stranger with the box of cigars didn't wait until he wasn't afraid anymore. | Rückblick q_messines lebend: der Mann mit der Zigarrenkiste geht |
| 1860,59 | And an eighteen year old from Schwandorf didn't wait until the hatred was gone. | Rückblick r_hand lebend: der Handschlag |
| 1865,49–1877,0 | Every one of them could have done otherwise. They chose the good anyway. Against their own feelings. That's not recklessness. It takes courage. And real strength. | die drei Augenblicke als gerahmte Bilder nebeneinander; Worte im Takt, die Rahmen werden Bernstein |
| 1877,56–1884,60 | And that's where the real turning point lies. Only through the good deed can the evil inside you begin to give way. | das Feindbild-Zeichen (rot) in der Mitte; Bernstein-Licht wächst, das Zeichen verblasst |
| 1885,22 | What happened next is in the letters they wrote afterward. | Rückblick s_ruhe (Miles' Stellung), Kopfzeile „THEIR LETTERS“ |
| 1888,47 | Miles can't bring himself to shoot them anymore. | Zitat in den Worten des Sprechers |
| 1891,43 | Bairnsfather finds not an atom of hate that day, on either side. | Rückblick u_schicksale (Bairnsfather zeichnet), Zitat im Takt |
| 1896,00–1901,72 | The good deed makes room for a better feeling. And that feeling makes the next good deed possible. | Kette als Schema: GOOD DEED → BETTER FEELING → NEXT GOOD DEED (Bernstein) |
| 1902,30–1914,59 | One whistle … two men in the wire. Two men lead to hundreds in a field. That's how good takes root. … one decision at a time. | Kette aus drei Bildern, die wächst: Pfiff (m) → zwei im Draht (n) → Hunderte auf dem Feld (p, Fußball); Bernstein-Glieder; zuletzt Blende auf die Westfront-Karte |

### x_schluss
| Zeit | Satz | Bild |
|---|---|---|
| 1915,13–1921,86 | These men didn't end the war. It went on for almost four more years, and many of them didn't survive it. | Westfront-Karte, Zeitstrahl DEC 1914 → NOV 1918 läuft, verhaltenes rotes Aufblitzen; Miles (30 DEC 1914) und Wenzl (6 MAY 1917) als Striche |
| 1922,53 / 1926,39 | You might think their step over the edge didn't matter in the end. It did. | das leere Niemandsland am Morgen (Welt aus r_hand); eine Bernstein-Spur führt vom deutschen Graben hinaus; „IT DID.“ |
| 1927,63–1938,51 | In the middle of the mud and the dying, their courage gave them a few unforgettable days. Days of peace, that men like Josef Wenzl would remember for the rest of their lives. | Rückblick p_weihnachtstag (Fußball), Tafel 24–26 DECEMBER 1914, „DAYS OF PEACE“ |
| 1938,99–1951,37 | And more than that. Only because they had the courage … were these letters ever written. That's the only reason their message can reach you … more than a hundred years later. | der Brief im Unterstand (Wenzl schreibt) → das Bild wird zur Karte, die auf einem Zeitstrahl 1914 → HEUTE reist, und kommt zuletzt groß auf den Zuschauer zu |
| 1951,81–1958,79 | No single act is meaningless. A whistle. An outstretched hand. A step nobody asked you to take. | je ein kurzes Bild: Pfiff (m), Hand (r), Schritt (q: einer geht allein mit der Zigarrenkiste hinaus) |
| 1959,27–1979,65 | What you do … helps decide what gets room in this world. It takes courage … strength to take that first step. But it's worth it. Because the bad inside you won't leave on its own. It only gives way to the good you do. | wieder das Niemandsland, die Sonne steigt, die Bernstein-Spur geht weiter hinaus; der kalte Dunst weicht |
| 1980,51 / 1983,80 | It sounds hard to believe. But it's the plain truth. | der Unterstand, Wenzl schreibt; die Kamera fährt den Weg des Filmanfangs rückwärts bis GENAU auf das erste Bild von a_brief; Zitat im Takt; Abblende 1985,4–1987,0 |
