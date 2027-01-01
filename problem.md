# Balanced Three-Letter Substrings

**Difficulty:** medium
**Time limit:** 1 second
**Memory limit:** 256 MB

## Problem Statement

You are given a string `S` of length `n` in which every character is `a`, `b` or `c`.

A substring `S[l..r]` (1 ≤ l ≤ r ≤ n) is the contiguous part of `S` from position `l` to position `r`, inclusive. A substring is **balanced** if it holds the same number of `a`, `b` and `c` characters.

Count the pairs `(l, r)` for which `S[l..r]` is balanced. Substrings are counted by position, so two equal substrings at different positions count as two.

## Input Format

- The first line contains one integer `n`, the length of the string.
- The second line contains the string `S`, made of exactly `n` characters, each of which is `a`, `b` or `c`.

## Output Format

Print one integer: the number of pairs `(l, r)` with `1 ≤ l ≤ r ≤ n` such that `S[l..r]` is balanced.

## Constraints

- `1 ≤ n ≤ 200 000`
- `|S| = n`
- Each character of `S` is `a`, `b` or `c`.
- The answer can be larger than 2^31 − 1 but always fits in a signed 64-bit integer.

## Samples

### Sample 1

Input:

```
6
abcabc
```

Output:

```
5
```

Explanation: the balanced substrings are
`S[1..3] = abc`, `S[2..4] = bca`, `S[3..5] = cab`, `S[4..6] = abc` and `S[1..6] = abcabc`.
Each holds as many `a` as `b` as `c`, and no other substring does, so the answer is 5.

### Sample 2

Input:

```
9
acbbcaacb
```

Output:

```
8
```

### Sample 3 (edge case)

Input:

```
1
b
```

Output:

```
0
```
