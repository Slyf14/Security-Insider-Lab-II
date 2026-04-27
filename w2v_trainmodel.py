import nltk
from gensim.models import Word2Vec, KeyedVectors
import os.path
import pickle
import sys

all_words = []

mode = "withString"  # default
if (len(sys.argv) > 1):
    mode = sys.argv[1]

# Loading the training corpus
print("Loading " + mode)
with open('w2v/pythontraining' + '_' + mode + "_X", 'r', encoding='utf-8') as file:
    pythondata = file.read().lower().replace('\n', ' ')

print("Length of the training file: " + str(len(pythondata)) + ".")
print("It contains " + str(pythondata.count(" ")) + " individual code tokens.")

# Preparing the dataset (or loading already processed dataset to not do everything again)
if (os.path.isfile('data/pythontraining_processed_' + mode)):
    with open('data/pythontraining_processed_' + mode, 'rb') as fp:
        all_words = pickle.load(fp)
    print("Loaded cached processed data.")
else:
    print("Now processing (this may take a while)...")
    processed = pythondata
    all_sentences = nltk.sent_tokenize(processed)
    all_words = [nltk.word_tokenize(sent) for sent in all_sentences]
    print("Saving processed data...")
    with open('data/pythontraining_processed_' + mode, 'wb') as fp:
        pickle.dump(all_words, fp)

print("Processing done.\n")

# Custom grid: 16 models (>15 as required by assignment)
# Format: (mincount, iterations, vector_size)
configs = [
    (10,  200, 300),   # REQUIRED: mincount=10, iterations=200, size=300
    (10,   50, 100),
    (10,  100, 100),
    (10,  100, 200),
    (10,  200, 100),
    (10,  200, 200),
    (10,   50, 300),
    (30,  100, 100),
    (30,  100, 300),
    (30,  200, 300),
    (50,  100, 100),
    (50,  100, 300),
    (50,  200, 300),
    (100, 100, 200),
    (100, 200, 300),
    (300, 100, 300),
]

total = len(configs)
for idx, (mincount, iterationen, s) in enumerate(configs):
    print("\n[{}/{}] {} W2V | mincount={} | iterations={} | size={}".format(
        idx + 1, total, mode, mincount, iterationen, s))
    fname = "w2v/word2vec_" + mode + str(mincount) + "-" + str(iterationen) + "-" + str(s) + ".model"

    if (os.path.isfile(fname)):
        print("  -> Model already exists, skipping.")
        continue
    else:
        print("  -> Training model...")
        model = Word2Vec(all_words, size=s, min_count=mincount, iter=iterationen, workers=4)
        model.save(fname)
        print("  -> Saved: " + fname)

print("\n\nAll {} models trained and saved in w2v/".format(total))
