from create_wav import *
import matplotlib.pyplot as plt
import numpy as np

samples_1 = create_music([-4], bpm=60, fade=0, duty_cycle=0.975, beat_stop=0.06/4)
samples_2 = create_music([-4,...,...,...,], bpm=240, fade=0)


fig,ax = plt.subplots()
#ax.plot(np.linspace(0,1,len(samples_1)), samples_1)
ax.plot(np.linspace(0,1,len(samples_2)), samples_2)
plt.show()


for n in range(len(samples_2)-1):
    if abs(samples_2[n]-samples_1[n])>1:
        print(n, samples_1[n], samples_2[n])
