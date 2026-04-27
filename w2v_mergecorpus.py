import sys
import os

fulltext = ""

mode = "withString"  # default
if len(sys.argv) > 1:
    mode = sys.argv[1]

i = 0
while True:
    fname = "w2v/pythontraining_" + mode + "_" + str(i)
    if not os.path.isfile(fname):
        break
    f = open(fname, "r", encoding='utf-8')
    contents = f.read()
    f.close()
    fulltext = fulltext + contents
    print("loaded " + str(i))
    i += 1

with open('w2v/pythontraining_' + mode + "_X", 'w', encoding='utf-8') as outfile:
    outfile.write(fulltext)

print("Merge complete! Parts merged: " + str(i) + " -> w2v/pythontraining_" + mode + "_X")
