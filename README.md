## String Matching: Naive and Rabin–Karp

This mini-project implements two classic string matching algorithms and lets you compare their behavior on the same input:

- **Naive (Brute-force)** matching
- **Rabin–Karp** matching with rolling hash

The CLI reports indices of matches plus metrics (comparisons, collisions, time) so you can observe how they differ in practice.

### Files
- `string_matching.py`: Implementations of Naive and Rabin–Karp, plus a CLI.

### Requirements
- Python 3.8+

### Running
You can provide the text and pattern as arguments, or run interactively.

Run with arguments:
```bash
python3 string_matching.py "ABABDABACDABABCABAB" "ABABCABAB"
```

Interactive mode (prompts for input):
```bash
python3 string_matching.py
```

Rabin–Karp parameters (optional):
```bash
python3 string_matching.py "AAAAAAAABAAAAAA" "AAAAAA" --modulus 101 --base 256
```

### Output Explained
For each algorithm you will see:
- **Occurrences**: starting indices where the pattern appears in the text
- **Character comparisons**: number of character checks (Naive and RK verification)
- **Hash comparisons (RK)**: number of rolling hash checks performed
- **Collisions (RK)**: times the hash matched but the characters did not
- **Time**: milliseconds elapsed

Example output:
```text
Input
- Text length: 19
- Pattern length: 9
- Pattern: 'ABABCABAB'

Naive Algorithm
- Occurrences: [10]
- Character comparisons: 23
- Time: 0.055 ms

Rabin-Karp Algorithm
- Occurrences: [10]
- Hash comparisons: 11
- Character verifications: 9
- Collisions: 0
- Time: 0.032 ms

Observation
- Both algorithms find the same occurrences.
- Naive compares every character at each shift; Rabin-Karp filters with hashes and only verifies characters when hashes match (collisions may add extra verification).
```

### How It Works
- **Naive**: For each possible shift, compare the pattern to the text character-by-character until a mismatch or full match.
- **Rabin–Karp**: Compute a rolling hash for the pattern and each text window. Compare hashes first; only when hashes match, verify characters to confirm or reject (collision) the match.

### Complexity
- **Naive**: worst-case \(O((n-m+1)\times m)\), best-case near \(O(n)\)
- **Rabin–Karp**: expected \(O(n+m)\) with a good modulus/base; worst-case \(O((n-m+1)\times m)\) when many collisions occur

### Tips for Observation
- Use repetitive texts/patterns (e.g., `text=AAAAAAAABAAAAAA`, `pattern=AAAAAA`) to see how collisions affect RK verifications.
- Try different `--modulus` primes to influence collision rates.

### License
MIT


