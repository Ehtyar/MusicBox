import math, random

def square_wave(t, freq, duty_cycle=0.5):
    if freq == 0:
        return 0
    return ((t*freq)%1.0 < duty_cycle)*2-1
    #return (int(t*freq) % 2)*2-1

def triangle_wave(t, freq):
    ...

def sine_wave(t, freq):
    if freq == 0:
        return 0
    return math.sin(t*freq*2*math.pi)

def exp_overtones(t,freq):
    if freq == 0:
        return 0
    wave = 0
    for i in range(20):
        wave += math.sin(t*freq*2*math.pi*(i+1))/2**i
    return wave

def instrument(t, freq, otones, dobaseboost=False):
    if freq == 0:
        return 0
    if dobaseboost:
        return baseboost(t, freq, otones)
    wave = 0
    for i in range(len(otones)):
        wave += otones[i]*math.sin(t*freq*2*math.pi*(i+1))
    return wave

def baseboost(t, freq, otones):
    if freq == 0:
        return 0
    wave = 0
    for i in range(1, len(otones)):
        wave += otones[i]*math.sin(t*freq*math.pi*(i+1))
    return wave
