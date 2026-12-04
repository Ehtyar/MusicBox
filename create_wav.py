import subprocess, os, sys, math, random
from ctypes import *
import itertools, operator

from wave_generators import *

def convert_bytes_to_structure(st, byte):
    # sizoef(st) == sizeof(byte)
    memmove(addressof(st), byte, sizeof(st))

def convert_to_bytes(st):
    buffer = create_string_buffer(sizeof(st))
    memmove(buffer, addressof(st), sizeof(st))
    return buffer.raw

"""struct wav_header {
	int RIFF;
	int RiffSize;  // Filesize-8
	int WAVE;
	int FMT;
	int FmtSize;
	short Format; //PCM==1
	short Channels;
	int SamplesPerSecond;
	int BytesPerSecond;
	short BlockAlign;
	short BitsPerSample;
	int DATA;
	int DataSize; // Filesize-44
};"""

def b_int(n):
    nn = c_int32(n)
    return (convert_to_bytes(nn))#[::-1]
def b_short(n):
    nn = c_int16(n)
    return (convert_to_bytes(nn))#[::-1]

def createWavHeader(Channels, SampleRate, BitRate, Samples ):
    FileSize = 44 + BitRate//8 * Channels * Samples;
    header = b""
    header +=         b'RIFF'        # int RIFF
    header += b_int  (FileSize - 8)  # int RiffSize
    header +=         b'WAVE'        # int WAVE
    header +=         b'fmt '        # int FMT
    header += b_int  (16)            # int FmtSize
    header += b_short( 1)            # short Format
    header += b_short(Channels)      # short Channels
    header += b_int  (SampleRate)    # int SamplesPerSecond
    header += b_int  (SampleRate * 16//8 * Channels) # int BytesPerSecond;
    header += b_short(Channels*(BitRate//8)) #short BlockAlign;
    header += b_short(16)            # int BitsPerSample
    header += b'data'                  # int DATA
    header += b_int  (FileSize - 44);#int DataSize; // Filesize-44
    return header

def tune_to_freq(tune):
    if tune == None:
        return 0
    return 440 * 2**(tune/12)

def transpose(melody, changing_notes):
    if not changing_notes:
        return melody
    print("transposing melody")
    for n, note in enumerate(melody):
        if isinstance(note, int):
            for change in changing_notes:
                if note % 12 == abs(change) % 12:
                    if change >= 0:
                        melody[n] = note + 1
                    else:
                        melody[n] = note - 1
    return melody

SampleRate = 25000

def create_music(melody, *args, bar=4, subbar=0, bar_offset=0, bpm=240, duty_cycle=0.9, beat_stop=0.06, wave_function=sine_wave, fade=1/16, **kwargs):
    print("calculating music")
    samples_per_beat = int(SampleRate/(bpm/60))
    
    music = []
    for i in range(len(melody)):
        if i+1 < len(melody) and melody[i+1] == ...:
            dc = 1
        else:
            dc = duty_cycle

        if melody[i] != ...:
            tune = melody[i]
            t=0
            length = 0
            accent = (i % bar == bar_offset) * 4000
            if subbar:
                accent += (i % subbar == bar_offset % subbar) * 2000
        else:
            length += 1
            #t += 1/SampleRate
        
        freq = tune_to_freq(tune)

        
        crescendo = freq * 2

        for j in range(samples_per_beat):
            volume = 5000 + crescendo + accent

            volume *= (j/samples_per_beat) * (-fade) + 1 - length * fade

            if j / samples_per_beat > dc:
                volume = 0
            elif dc < 1:
                if j / samples_per_beat > dc - beat_stop:
                    volume *= (j/samples_per_beat - (dc-beat_stop)) * (-1/beat_stop) + 1
            if length == 0 and j / samples_per_beat < beat_stop:
                volume *= (j/samples_per_beat-beat_stop)/beat_stop +1

            t += 1/SampleRate
            ton = wave_function(t, freq, *args, **kwargs) * volume
            music.append(ton)
        
    return music

def scale_to_max(sample_arrays,maximum):
    m = maximum/max(max(map(max,sample_arrays)),-min(map(min,sample_arrays)))
    for sample_array in sample_arrays:
        scale(sample_array,m)

def save_as_wav(*sample_arrays, play=True, filename="created_music", scale_to_maximum=True):

    print ("converting to wav")
    if scale_to_maximum:
        scale_to_max(sample_arrays,2**15-1)
    zipped_sample_arrays = tuple(itertools.zip_longest(*sample_arrays,fillvalue=0))
    header = createWavHeader(len(sample_arrays), SampleRate, 16, len(zipped_sample_arrays))
    
    music = bytearray() #todo: precalculate size
    for samples in zipped_sample_arrays:
        for sample in samples:
            clamped_sample = min(2**15-1, max(-2**15+1, sample))
            encoded_value = b_short(int(clamped_sample))
            music.extend(encoded_value)
            # overflow warning
            if sample != clamped_sample:
                print("clipping problem when encoding:", sample)

    wav = header + music

    print ("saving to file")
    filepath = os.path.abspath(filename+".wav")
    with open(filepath,"wb") as musicfile:
        musicfile.write(wav)

    # Now play it:
    if play:
        print("playing")

        if sys.platform.startswith('darwin'):
            subprocess.call(('open', filepath))
        elif os.name == 'nt':
            os.startfile(filepath)
        elif os.name == 'posix':
            subprocess.call(('xdg-open', filepath))
save = save_as_wav

def scale(sample_array, scalar):
    for i in range(len(sample_array)):
        sample_array[i] *= scalar


def merge(sample_arrays,weights=None):
    print("merging tracks")
    if weights:
        for weight, sample_array in zip(weights, sample_arrays):
            scale(sample_array, weight)
    return list(map(sum, itertools.zip_longest(*sample_arrays, fillvalue=0)))

def create_wav(melodies, filename, *args, changing_notes=[], play=True, save_parts=False, **kwargs):
    sample_arrays = []
    for melody in melodies:
        melody = transpose(melody, changing_notes)
        
        #convert to samples
        sample_arrays.append(create_music(melody, *args, **kwargs))
        if save_parts:
            name = filename+"_part"+str(n+1)
            save_as_wav(sample_arrays[-1], play=False, filename=name)

    #save complete file
    sample_array = merge(sample_arrays)
    save_as_wav(sample_array, play=play, filename=filename)

if __name__=="__main__":

    melody = [0,2,4,5,
              7,...,7,...,
              9,9,9,9,
              7,...,None,None,
              9,9,9,9,
              7,...,None,None,
              5,5,5,5,
              4,...,4,...,
              7,7,7,7,
              0,...,None,None]

    sample_array = create_music(melody,bpm=160)
    save_as_wav(sample_array)
