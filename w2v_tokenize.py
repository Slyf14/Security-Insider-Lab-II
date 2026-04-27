import sys
import io
import tokenize

mode = "withString"  # default
if len(sys.argv) > 1:
    mode = sys.argv[1]

pythondata = ""
count = 0
totalcount = 0
part = 0

print("Tokenizing corpus in mode:", mode)

with open("w2v/pythontraining_edit.txt", "r", encoding="utf-8", errors="replace") as f:
    contents = f.read()

# Split by \n\n to process individual files and prevent a single syntax error from crashing the whole script
chunks = contents.split("\n\n")

for chunk in chunks:
    if not chunk.strip():
        continue
    
    chunk_io = io.StringIO(chunk)
    try:
        for tok in tokenize.generate_tokens(chunk_io.readline):
            totalcount += 1
            count += 1
            if totalcount % 500000 == 0:
                print("Processed tokens:", totalcount)
                
            tok_type_name = tokenize.tok_name[tok.type]
            content = tok.string
            
            if '"""' in content or "'''" in content:
                continue
            if tok_type_name == "COMMENT":
                continue
                
            if mode == "withoutString" and tok_type_name == "STRING":
                content = '"string"'
                
            if tok_type_name in ("NL", "NEWLINE"):
                pythondata += "\n"
            elif tok_type_name == "INDENT":
                pythondata += "  "
            else:
                # clean up token content to prevent formatting issues
                content = content.replace("\n", " ").replace("\r", "")
                pythondata += " " + content
                
            # Save in parts to reduce computational load
            if count > 1000000:
                print("saving part " + str(part) + " (" + mode + ") " + str(totalcount))
                with open("w2v/pythontraining_" + mode + "_" + str(part), 'w', encoding='utf-8') as outfile:
                    outfile.write(pythondata)
                pythondata = ""
                part += 1
                count = 0
    except Exception:
        # Ignore IndentationErrors or TokenErrors in broken chunks and move on
        pass

# Save any remaining data
if pythondata.strip():
    print("saving final part " + str(part) + " (" + mode + ") " + str(totalcount))
    with open("w2v/pythontraining_" + mode + "_" + str(part), 'w', encoding='utf-8') as outfile:
        outfile.write(pythondata)

print("Tokenization complete!")

print("Tokenization complete! Parts saved: " + str(part + 1))
