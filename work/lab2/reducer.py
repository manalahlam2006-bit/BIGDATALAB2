import sys
from itertools import groupby
pairs = (line.rstrip("\r\n").split("\t", 1) for line in sys.stdin if "\t" in line)
for key, rows in groupby(pairs, key=lambda row: row[0]):
    print(f"{key}\t{sum(int(value) for _, value in rows)}")
