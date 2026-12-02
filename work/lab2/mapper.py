import sys
for line in sys.stdin:
    fields = line.rstrip("\r\n").split("\t")
    if len(fields) == 6:
        print(f"{fields[4]}\t1")
