import time
from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class MatchResult:
    pattern: str
    text_length: int
    pattern_length: int
    occurrences: List[int]
    char_comparisons: int
    hash_comparisons: int
    collisions: int
    elapsed_ms: float


def naive_search(text: str, pattern: str) -> MatchResult:
    start = time.perf_counter()
    n = len(text)
    m = len(pattern)

    occurrences: List[int] = []
    char_comparisons = 0

    if m == 0 or m > n:
        end = time.perf_counter()
        return MatchResult(
            pattern=pattern,
            text_length=n,
            pattern_length=m,
            occurrences=occurrences,
            char_comparisons=char_comparisons,
            hash_comparisons=0,
            collisions=0,
            elapsed_ms=(end - start) * 1000.0,
        )

    for shift in range(n - m + 1):
        match_here = True
        for j in range(m):
            char_comparisons += 1
            if text[shift + j] != pattern[j]:
                match_here = False
                break
        if match_here:
            occurrences.append(shift)

    end = time.perf_counter()
    return MatchResult(
        pattern=pattern,
        text_length=n,
        pattern_length=m,
        occurrences=occurrences,
        char_comparisons=char_comparisons,
        hash_comparisons=0,
        collisions=0,
        elapsed_ms=(end - start) * 1000.0,
    )


def rabin_karp(text: str, pattern: str, base: int = 256, modulus: int = 101) -> MatchResult:
    start = time.perf_counter()
    n = len(text)
    m = len(pattern)

    occurrences: List[int] = []
    char_comparisons = 0
    hash_comparisons = 0
    collisions = 0

    if m == 0 or m > n:
        end = time.perf_counter()
        return MatchResult(
            pattern=pattern,
            text_length=n,
            pattern_length=m,
            occurrences=occurrences,
            char_comparisons=char_comparisons,
            hash_comparisons=hash_comparisons,
            collisions=collisions,
            elapsed_ms=(end - start) * 1000.0,
        )

    # Precompute base^(m-1) % modulus for removing the leading char
    high_base_power = pow(base, m - 1, modulus)

    # Initial hash values for pattern and first window of text
    pattern_hash = 0
    window_hash = 0
    for j in range(m):
        pattern_hash = (base * pattern_hash + ord(pattern[j])) % modulus
        window_hash = (base * window_hash + ord(text[j])) % modulus

    for shift in range(n - m + 1):
        # Compare hash values first
        hash_comparisons += 1
        if pattern_hash == window_hash:
            # Verify characters to avoid false positives due to collisions
            match_here = True
            for j in range(m):
                char_comparisons += 1
                if text[shift + j] != pattern[j]:
                    match_here = False
                    collisions += 1  # Hash matched but characters did not
                    break
            if match_here:
                occurrences.append(shift)

        # Compute next window hash using rolling hash
        if shift < n - m:
            leading_char = ord(text[shift])
            trailing_char = ord(text[shift + m])
            window_hash = (
                (window_hash - leading_char * high_base_power) * base + trailing_char
            ) % modulus

            # Ensure positive modulo result
            if window_hash < 0:
                window_hash += modulus

    end = time.perf_counter()
    return MatchResult(
        pattern=pattern,
        text_length=n,
        pattern_length=m,
        occurrences=occurrences,
        char_comparisons=char_comparisons,
        hash_comparisons=hash_comparisons,
        collisions=collisions,
        elapsed_ms=(end - start) * 1000.0,
    )


def print_comparison(text: str, pattern: str) -> None:
    naive_result = naive_search(text, pattern)
    rk_result = rabin_karp(text, pattern)

    print("Input")
    print(f"- Text length: {naive_result.text_length}")
    print(f"- Pattern length: {naive_result.pattern_length}")
    print(f"- Pattern: '{pattern}'\n")

    print("Naive Algorithm")
    print(f"- Occurrences: {naive_result.occurrences}")
    print(f"- Character comparisons: {naive_result.char_comparisons}")
    print(f"- Time: {naive_result.elapsed_ms:.3f} ms\n")

    print("Rabin-Karp Algorithm")
    print(f"- Occurrences: {rk_result.occurrences}")
    print(f"- Hash comparisons: {rk_result.hash_comparisons}")
    print(f"- Character verifications: {rk_result.char_comparisons}")
    print(f"- Collisions: {rk_result.collisions}")
    print(f"- Time: {rk_result.elapsed_ms:.3f} ms\n")

    print("Observation")
    if naive_result.occurrences == rk_result.occurrences:
        print("- Both algorithms find the same occurrences.")
    else:
        print("- Occurrences differ (this should not happen if implemented correctly).")
    print(
        "- Naive compares every character at each shift; Rabin-Karp filters with hashes and"
        " only verifies characters when hashes match (collisions may add extra verification)."
    )


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Compare Naive and Rabin-Karp string matching algorithms."
    )
    parser.add_argument("text", type=str, nargs="?", help="Text to search in")
    parser.add_argument("pattern", type=str, nargs="?", help="Pattern to search for")
    parser.add_argument(
        "--modulus",
        type=int,
        default=101,
        help="Prime modulus used in Rabin-Karp (default: 101)",
    )
    parser.add_argument(
        "--base",
        type=int,
        default=256,
        help="Alphabet base used in Rabin-Karp (default: 256)",
    )

    args = parser.parse_args()

    if args.text is None or args.pattern is None:
        try:
            text = input("Enter text: ")
            pattern = input("Enter pattern: ")
        except KeyboardInterrupt:
            return
    else:
        text = args.text
        pattern = args.pattern

    # Run default comparison first
    print_comparison(text, pattern)

    # If user provided custom base/modulus, show an additional RK run
    if args.modulus != 101 or args.base != 256:
        print("\nRabin-Karp with custom parameters")
        rk_custom = rabin_karp(text, pattern, base=args.base, modulus=args.modulus)
        print(f"- Occurrences: {rk_custom.occurrences}")
        print(f"- Hash comparisons: {rk_custom.hash_comparisons}")
        print(f"- Character verifications: {rk_custom.char_comparisons}")
        print(f"- Collisions: {rk_custom.collisions}")
        print(f"- Time: {rk_custom.elapsed_ms:.3f} ms")


if __name__ == "__main__":
    main()


