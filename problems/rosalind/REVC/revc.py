import sys

_COMP = str.maketrans("ACGT", "TGCA")


def revcomp(dna: str) -> str:
    return dna.translate(_COMP)[::-1]


def read_fasta(path: str) -> str:
    with open(path) as f:
        return "".join(line.strip() for line in f if not line.startswith(">"))


if __name__ == "__main__":
    print(revcomp(read_fasta(sys.argv[1])))
