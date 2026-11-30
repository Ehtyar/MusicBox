from create_wav import *

def wav_from_text(filename, play=True, save_parts=False):
    #get data from file
    print("reading file")
    file = open("sheets/"+filename,"r")
    lines = file.readlines()
    file.close()

    #metadata
    metadata = lines[0].split(",")
    bpm,bar,subbar = int(metadata[0]),int(metadata[1]),int(metadata[2])
    match metadata[3]:
        case "sine":
            wave_function = sine_wave
        case "test1":
            wave_function = instrument
            otones=[1,0.7,0.5,0.4,0.3,0.33,0.2]
        case "test2":
            wave_function = instrument
            otones=[1,0.01,0.05,0.005,0.03,0,0.02]
        case "exp":
            wave_function = exp_overtones
            
    changing_notes = []# for transposition
    for change in metadata[4:]:
        try:
            changing_notes.append(int(change))
        except ValueError:
            pass
        
    
    sample_arrays = []
    for n,line in enumerate(lines[1:]):
        print("making melody")
        premelody = line.split(",")#still text
        melody = []
        loopstack = []
        for note in premelody:#convert to actual melody
            try:
                melody.append(int(note))
                for n in range(len(loopstack)):
                    loopstack[n].append(int(note))
            except ValueError:
                if note == " ":
                    melody.append(None)
                    for n in range(len(loopstack)):
                        loopstack[n].append(None)
                elif note == ".":
                    melody.append(...)
                    for n in range(len(loopstack)):
                        loopstack[n].append(...)
                elif note == "ls":
                    loopstack.append([])
                elif note[:2] == "le":
                    melody.extend(loopstack[-1]*(int(note[2:])-1))
                    for n in range(len(loopstack)-1):
                        loopstack[n].extend(loopstack[-1]*(int(note[2:])-1))
                    loopstack.pop(-1)
                elif note[:1] == "b":
                    pass # how do i make blocks?
                elif note == "\n":
                    pass
                else:
                    raise ValueError("Note not interpretable: ," + note + ",")

        melody = transpose(melody, changing_notes)
        
        #convert to samples
        if wave_function == instrument:
            sample_arrays.append(create_music(melody, otones, bpm=bpm, bar=bar, subbar=subbar, wave_function=wave_function, dobaseboost=(n==3)))
        else:
            sample_arrays.append(create_music(melody,bpm=bpm,bar=bar,subbar=subbar,wave_function=wave_function))
        if save_parts:
            if n < 4:
                name = "music/"+filename+"_"+["Sopran","Alt","Tenor","Bass"][n]
            else:
                name = "music/"+filename+"_part"+str(n+1)
            save_as_wav(sample_arrays[-1], play=False, filename=name)

    #save complete file
    sample_array = merge(sample_arrays)
    save_as_wav(sample_array, play=play, filename="music/"+filename)


if __name__ == "__main__":
    while True:
        name = input("make music from which file?\n")
        if name == "quit":
            break
        if name == "all":
            songs = ["Bleibet hier","Bless_the_Lord","Christe lux mundi","Dans nos obscurites","Frieden Frieden","In resurrectione tua","ledere nacht","Nada te turbe"]
            for song in songs:
                print(song)
                wav_from_text(song,play=False)
        else:
            try:
                wav_from_text(name)
            except Exception as err:
                print("An error occurred:", repr(err))
