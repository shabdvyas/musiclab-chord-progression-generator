"""Diatonic chord progressions with Roman numerals."""
NOTES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
MAJOR = [0,2,4,5,7,9,11]
MINOR = [0,2,3,5,7,8,10]
QUALITIES = {"major": ["", "m", "m", "", "", "m", "dim"],
             "minor": ["m", "dim", "", "m", "m", "", ""]}
ROMAN = {"major": ["I","ii","iii","IV","V","vi","vii°"],
         "minor": ["i","ii°","III","iv","v","VI","VII"]}

def diatonic_chords(root, mode="major"):
    scale = MAJOR if mode == "major" else MINOR
    base = NOTES.index(root)
    return [(ROMAN[mode][i], NOTES[(base + step) % 12] + QUALITIES[mode][i])
            for i, step in enumerate(scale)]

def progression(root, numerals, mode="major"):
    chords = dict(diatonic_chords(root, mode))
    return [chords[n] for n in numerals]

if __name__ == "__main__":
    templates = {"Pop (I-V-vi-IV)": ["I","V","vi","IV"],
                 "Jazz (ii-V-I)": ["ii","V","I"],
                 "50s (I-vi-IV-V)": ["I","vi","IV","V"],
                 "Andalusian-ish (vi-IV-I-V)": ["vi","IV","I","V"]}
    for key in ("C", "G", "D", "F"):
        print(f"Key of {key} major: " +
              ", ".join(f"{r}={c}" for r, c in diatonic_chords(key)))
        for name, nums in templates.items():
            print(f"  {name:<28} {' - '.join(progression(key, nums))}")
    print("A minor chords:", ", ".join(f"{r}={c}" for r, c in diatonic_chords("A", "minor")))
    print("A minor i-VI-III-VII:", " - ".join(progression("A", ["i","VI","III","VII"], "minor")))
