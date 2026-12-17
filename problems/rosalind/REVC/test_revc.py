import random

from revc import revcomp


def test_sample():
    assert revcomp("AAAACCCGGT") == "ACCGGGTTTT"


def test_complements():
    assert revcomp("A") == "T"
    assert revcomp("C") == "G"
    assert revcomp("G") == "C"
    assert revcomp("T") == "A"


def test_involution():
    rng = random.Random(42)
    for _ in range(100):
        s = "".join(rng.choice("ACGT") for _ in range(rng.randint(1, 200)))
        assert revcomp(revcomp(s)) == s
