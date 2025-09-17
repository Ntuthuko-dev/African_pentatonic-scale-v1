import random
from music21 import stream, note

african_pentatonic=stream.Stream()
bar1=["C","G","F","E"]
bar2=["C","G","F","E"]
bar3=["C","G","F","E"]
bar4=["C","B","F","E"]

bar5=["C","G","F","E"]
bar6=["C","G","F","E"]
bar7=["C","G","F","E"]
bar8=["C","B","G","E"]

bar9=["G","E","C","G"]
bar10=["F","E","C","F"]
bar11=["G","E","C","G"]
bar12=["B","G","E","C"]

bar13=["C","G","F","E"]
bar14=["C","G","F","E"]
bar15=["C","G","F","E"]
bar16=["C","C","C","C"]

notes=[bar1,bar2,bar3,bar4,bar5,bar6,bar7,bar8,bar9,bar10,bar11,bar12,bar13,bar14,bar15,bar16]

for i in range(15):
    #print(notes[i])
    pitch=random.choice(notes[i])
    african_pentatonic.append(note.Note(pitch,quarterLength=1))
    african_pentatonic.write("midi",fp="my_african_riff.midi")
print("african_pentatonic saved as african_pentatonic.mp3 format")