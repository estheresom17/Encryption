"""
attack.py

Brute-force cryptanalysis of 1-byte XOR-encrypted files.
Tries all 256 keys and scores the resulting plaintext to find the best guess.
"""

from pathlib import Path


def score_plaintext(data: bytes) -> float:
    """
    Heuristic scoring function for 'how readable' the data is.

    Simple idea:
      - Reward printable ASCII characters and common whitespace.
      - Penalize non-printable / weird bytes.

    This is not perfect, but good enough for demonstrating the weakness.
    """
    score = 0.0
    for b in data:
        # Printable ASCII range: space (32) to '~' (126)
        if 32 <= b <= 126:
            score += 1.0
            # Slight bonus for space, very common in English text.
            if b == 32:
                score += 0.3
        # Common whitespace: tab, newline, carriage return
        elif b in (9, 10, 13):
            score += 0.5
        else:
            score -= 1.0
    return score


def brute_force_attack(cipher_path: str):
    """
    Perform brute-force attack on a 1-byte XOR-encrypted file.

    :param cipher_path: Path to the ciphertext file.
    :return: (best_key, preview_text, best_score)
             - best_key: integer 0–255
             - preview_text: short UTF-8-decoded preview of the guessed plaintext
             - best_score: score of the best candidate
    :raises FileNotFoundError: If cipher file does not exist.
    """
    path = Path(cipher_path)
    if not path.is_file():
        raise FileNotFoundError(f"Encrypted file not found: {cipher_path}")

    # Read just a sample (e.g., 4 KB). This is enough to detect readability.
    with path.open("rb") as f:
        sample = f.read(4096)

    if not sample:
        raise ValueError("Encrypted file is empty, cannot attack.")

    best_key = None
    best_score = float("-inf")
    best_plain = None

    # Try all 256 possible 1-byte keys
    for key in range(256):
        candidate = bytes(b ^ key for b in sample)
        s = score_plaintext(candidate)
        if s > best_score:
            best_score = s
            best_key = key
            best_plain = candidate

    # Decode a short preview; replace errors to avoid crashes
    preview = (best_plain[:200]).decode("utf-8", errors="replace")

    return best_key, preview, best_score
