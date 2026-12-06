import subprocess, os, sys, wave, numpy as np
sys.path.insert(0, 'ausgabe/code')
S = '/tmp/claude-0/s/175142447283/scratchpad'; SR = 44100
VID = 'ausgabe/vertont/f5c-komplett-ohne-geraeusche.mp4'
FB, FM = '/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def dec(path, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-t', str(t)] if ss is not None else []) + ['-i', path, '-vn', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype='<i2').astype(np.float64) / 32768
def snd(name, peak_db, maxlen=None):
    if name == 'synth':
        import sfx; x = sfx.sound('draw')
    else:
        x = dec('%s/prev/%s.mp3' % (S, name))
    nz = np.nonzero(np.abs(x) > 0.02 * np.abs(x).max())[0]
    x = x[max(0, nz[0] - 200):]
    if maxlen and len(x) > maxlen * SR:
        x = x[:int(maxlen * SR)].copy(); n = int(0.5 * SR); x[-n:] *= np.linspace(1, 0, n)
    return x / np.abs(x).max() * 10 ** (peak_db / 20)
def wav(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -0.95, 0.95) * 32767).astype('<i2').tobytes())
segs = []
def esc(s): return s.replace(':', r'\:').replace("'", "’").replace(',', r'\,')
def enc(vin, audio, dur, texts):
    n = len(segs); a = '%s/aud/a%03d.wav' % (S, n); out = '%s/aud/s%03d.mp4' % (S, n)
    wav(a, audio)
    dt = ','.join("drawtext=fontfile=%s:text='%s':x=%s:y=%s:fontsize=%d:fontcolor=%s:box=1:boxcolor=black@0.65:boxborderw=14" % (f, esc(t), x, y, sz, c) for t, f, x, y, sz, c in texts)
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + vin + ['-i', a, '-vf', 'scale=1280:720,fps=30,' + dt, '-map', '0:v', '-map', '1:a', '-t', '%.3f' % dur,
                    '-c:v', 'libx264', '-crf', '24', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-ac', '2', out], check=True)
    segs.append(out)
def black(dur): return ['-f', 'lavfi', '-i', 'color=c=0x0A0F19:s=1280x720:r=30:d=%.3f' % dur]
CATS = [
 ("1 · KAMERAFAHRT / ZOOM / SCHNITT", "z. B. 0:02 Zoom hinaus auf Europa", -19, (0.3, 7.0), [1.3, 2.85, 4.75], 1.6,
  [("whoosh_soft_short", "Whoosh, Soft, Short"), ("whoosh_airy", "Whoosh, Soft Airy"), ("whoosh_crisp", "Whoosh, Airy, Clean, Crisp")]),
 ("2 · PUNKT / FIGUR ERSCHEINT", "z. B. 0:11 die sechs Punkte", -21, (11.0, 8.0), [11.78, 12.72, 14.06, 15.34, 16.60, 17.94], 1.0,
  [("pop_bubbly", "UI Click, Bubbly"), ("pop_glass", "Pops, Glass"), ("pop_bloop", "Pops, Wobble, Bloop")]),
 ("3 · LINIE / PFEIL WIRD GEZOGEN", "z. B. 2:13 Zeitleiste", -23, (132.5, 6.0), [133.68, 134.95], 1.2,
  [("synth", "leises Rauschen (bisher)"), ("marker_line", "Marker Pen, Draw Line"), ("crayon", "Crayon, Draw Straight Line")]),
 ("4 · WAGEN FÄHRT / RAST VORBEI", "z. B. 0:34 die Kolonne fährt an", -19, (33.0, 6.0), [34.3], 3.5,
  [("vintage_car", "Vintage Car, Drive Past"), ("swish_flyby", "Swish, Short, Flyby"), ("whoosh_light", "Whoosh, Designed, Light")]),
 ("5 · DUMPFER AKZENT", "z. B. 11:50 NOT ENOUGH, Fehlversuche", -18, (708.5, 5.5), [710.82], 2.0,
  [("boom_deep", "Cinematic Deep Boom"), ("boom_muffled", "Deep Rumble, Muffled, Short"), ("boom_low", "Cinematic Hit, Low Boom")]),
 ("6 · BOMBE", "5:42 Explosion unter dem Wagen dahinter", -11, (340.5, 7.0), [342.8], 4.0,
  [("bomb", "Bomb, Small, Detonation 03"), ("bomb_04", "Bomb, Small, Detonation 04"), ("explosion_real", "Explosion, Real, Medium")]),
 ("7 · SPRUNG INS WASSER", "5:50 Nr. 3 springt in den Fluss", -15, (349.0, 6.0), [350.66], 3.0,
  [("splash", "Person Dive In Water 02"), ("splash_jump", "Jump Into Pool, Straight 01"), ("splash_dive", "Person Dive In Water 01")]),
 ("8 · PISTOLENSCHUSS", "8:56 die zwei Schüsse", -9, (534.5, 7.0), [536.67, 538.11], 1.8,
  [("shot_a", "Pistol, Gunshot, Exterior 03"), ("shot_b", "Pistol, Gunshot, Exterior 01"), ("pistol_03", "Pistol, Shot 03")]),
 ("9 · TEXTTAFEL ERSCHEINT (derzeit still)", "z. B. 1:21 Tafel SOPHIE · vierte Wahl: kein Ton", -24, (80.0, 5.0), [81.28], 1.0,
  [("ui_swish", "UI Motion, Short Swish"), ("paper_slide", "Paper, Envelope, Slide"), ("card_slide", "Playing Card, Slide On Table")]),
]
for ci, (title, where, db, (c0, cd), evs, maxlen, opts) in enumerate(CATS):
    enc(black(2.6), np.zeros(int(2.6 * SR)), 2.6, [(title, FB, '(w-text_w)/2', 'h/2-50', 46, 'white'), (where, FM, '(w-text_w)/2', 'h/2+30', 28, '0xB8C4D8')])
    voice = dec(VID, c0, cd)
    for oi, (name, label) in enumerate(opts):
        x = snd(name, db, maxlen); tag = "%s%s" % (title.split(' ')[0], "ABC"[oi])
        d = 0.5 + len(x) / SR + 0.7 + len(x) / SR + 0.5
        a = np.zeros(int(d * SR)); i = int(0.5 * SR); a[i:i + len(x)] += x; i = int((0.5 + len(x) / SR + 0.7) * SR); a[i:i + len(x)] += x
        enc(black(d), a, d, [("%s  ·  %s" % (tag, label), FB, '(w-text_w)/2', 'h/2-30', 40, 'white'), ("allein, zweimal", FM, '(w-text_w)/2', 'h/2+40', 26, '0xB8C4D8')])
        b = np.zeros(int(cd * SR)); b[:len(voice)] += voice[:len(b)]
        for e in evs:
            i = int((e - c0) * SR); b[i:i + len(x)] += x[:len(b) - i]
        enc(['-ss', str(c0), '-t', str(cd), '-i', VID], b, cd, [("%s  ·  %s  ·  im Film" % (tag, label), FB, '40', 'h-80', 30, 'white')])
open(S + '/aud/list.txt', 'w').write(''.join("file '%s'\n" % s for s in segs))
