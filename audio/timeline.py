# Alexander Kielland picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 3.196, 2: 8.657, 3: 14.091, 4: 17.988, 5: 20.214, 6: 26.456, 7: 28.035, 8: 31.852, 9: 33.646, 10: 35.441, 11: 38.421, 12: 42.965, 13: 45.919, 14: 48.064, 15: 51.772, 16: 59.363, 17: 60.915, 18: 62.224}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: Ekofisk, North Sea
SETTING_END = SENT[4]                    # storm pushes against the steel
HOOP = SENT[3]
SLIP = SENT[3]                           # aboard: 212 people eating/resting
BURST_SENT = 27.571                     # "broke": D6 brace parts
BURST = 27.571
NOWARN = SENT[5]
BLAST = SENT[7]                          # other braces fail, leg tears away
WALL = SENT[7] + 1.5
GALLONS = 42.567                         # capsized (quiet)
WAVE = SENT[11]                          # listed, cables snapped
TEA = SENT[8]                            # table analogy
WAKE = SENT[13]                         # 123 did not come home
SNAP = 27.571                            # brace snap
DIED2 = SENT[13]
LUCKILY = SENT[8]                       # music returns at table analogy
UNLUCKY = SENT[10]
VAT = SENT[5]                           # D6 brace cutaway
HOOPS = SENT[5]
STRAIN = 23.264                          # fatigue crack growing
BALLOON = SENT[8]                        # table-leg analogy
POP = 35.583                             # table tips
AFTER = SENT[12]                         # 89 survived / memorial lights
CENTURY = SENT[16]
THEATRE = SENT[16]                       # table replaced / memorial
STILL = SENT[18]                         # smallest crack, closest look
END = DUR

# music dropout: silent from the brace breaking through the leg
# tearing away, returning quietly at the table analogy.
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
