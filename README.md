# Music box
This wav file generator was initially built in the ProgrammierAG of the MCG until 2021 but has since been expanded.

## How to use
There are three options to use this wav file generator.
Note: for this program beats are always measured in terms of the smallest interval that occurs in the piece.
### Supply a sheet file (recommended)
The easiest way to generate a complicated piece of music is to write a sheet file, add it to the sheets directory and run the python script ```wav_from_text.py```. Just provide the name of the file and the music will be generated.

The sheet file is constructed like this: 

The first line is for metadata. ```beats_per_minute,beats_to_a_bar,beats_to_a_quarter_note,wave_function,``` Note again that beats are the smallest interval that occurs in the piece. This is followed by a notation to change to a different scale if necessary.

The next lines represent one voice each. Put a continuous stream of the notes for that voice, separated by comma. The pitch of a note is determined by a number in halve steps above (positive) or below (negative) the central A. See the Notenübersetzung.png for reference. The note is one beat long by default. Extend it by one beat using a ```.```. Example: ```-2,.,.,.,``` is a note lasting 4 beats. Use a space character to add a beat of pause.

Just transcribe all required voices like this, each in its own line in the sheet file.

### Write your own script
You can also import ```create_wav.py``` into your own script. Please refer to its docu for more info. Here melodies are represented as lists of integers (see above), ellipses ```...``` for extension and ```None``` type objects for pause.

### Make the music interactively
You can also run the script ```create_wav_interactive.py```. It will prompt you to input a melody and will generate music from it immediately. Unfortunately it only supports two octaves and one melody at a time. However, here you can use letters to reference the notes.
