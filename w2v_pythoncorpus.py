from pydriller import Repository
import sys
import os

# Collect all python code for building a corpus to train the word2vec model
# Repositories from the assignment (Table 1)
repos = [
    "https://github.com/numpy/numpy",
    "https://github.com/django/django",
    "https://github.com/scikit-learn/scikit-learn",
    "https://github.com/tensorflow/tensorflow",
    "https://github.com/scipy/scipy",
    "https://github.com/pallets/flask",
    "https://github.com/sqlmapproject/sqlmap",
    "https://github.com/docker/compose",
]

for r in repos:
    print("Processing: " + r)
    files = []
    repo_code = "" # Store only current repo's code
    for commit in Repository(r).traverse_commits():
        for m in commit.modified_files:
            filename = m.new_path

            if filename is not None:
                if ".py" in filename:
                    if filename not in files:
                        code = m.source_code
                        if code is not None:
                            try:
                                repo_code = repo_code + "\n\n" + code
                                files.append(filename)
                            except Exception as e:
                                print("Skipping file due to error: " + str(e))

    print("Done with: " + r + " | Files collected: " + str(len(files)))
    
    with open('w2v/pythontraining.txt', 'a', encoding='utf-8', errors='replace') as outfile:
        outfile.write("\n\n" + repo_code)

print("\nCorpus creation complete! Saved to w2v/pythontraining.txt")
