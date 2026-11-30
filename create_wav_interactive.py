import create_wav as cw

melody = input("Please input a melody using C-H and c-h for notes.\nUse space for brek and - for holding last note.\n")

def parse(note):
    return {
        "C": -21,
        
        "D": -19,

        "E": -17,
        "F": -16,

        "G": -14,

        "A": -12,

        "H": -10,
        "c":  -9,

        "d":  -7,

        "e":  -5,
        "f":  -4,

        "g":  -2,

        "a":   0,

        "h":   1,

        " ":None,#pause
        "-": ...,#keep tune
    }[note]
            
melody = list(map(parse, melody))

music = cw.create_music(melody, bpm = 120)

cw.save_as_wav(music)
