# TritProof reference contract 1.0 (RC)
Normative profile: mathematical integers; trit {-1,0,+1}; unsigned radix digit=t+1.
B27 symbol alphabet ASCII lowercase a-z + space, ID = 13+9*t0+3*t1+t2.
CRT108 split x mod 4 and 27, join (81*a+28*b) mod 108. This is a mathematical
ring, not a claim that every residue is linguistically valid.
T5 encodes up to five MSB-first digits with zero digit padding; reject >242,
wrong length or nonzero padding. Count is mandatory; wire ABI is CDC-T5,
not TritLang 2-bit or TritCore TCB1. Native functions support a single group.
Dot product: INT8 inputs and trits, n<=16777215, int32 result. All prefix sums
are bounded by 128*n. No scale/floating point or model accuracy guarantee.
C functions require caller-owned valid buffers, correct lengths, and no
overlap. No proof of pointer validity or compiled binary. Errors do not
modify outputs.
CVNSS lossless profile retains strict original UTF-8 bytes, projection only
metadata; hash detects corruption, not authentication. The registry validator
checks injectivity of (spelling, variant) keys. Neither proves linguistic
correctness nor checks oracle consistency in the generic envelope.
MIR reference: pure scalar checked symmetric int32; folding must preserve
overflow errors. Lean establishes mathematical unbounded addition rewrite;
checked Python evaluation is separately tested, not formally refined.
BL: B27/T5 run transform only (BLT1 tag 0 literal / tag 1 trytes); expected
size 1..65536, canonical uint32 LEB128, bounded output. No full archive,
DEFLATE, Brotli, filesystem, or authentication proof.
