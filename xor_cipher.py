"""
xor_cipher.py

Core XOR-based file encryption/decryption.
The same function is used for both operations because XOR is symmetric.
"""

from pathlib import Path


def xor_file(input_path: str, output_path: str, key: int) -> None:
    """
    Encrypt or decrypt a file using a 1-byte XOR cipher.

    :param input_path: Path to input file (plaintext or ciphertext).
    :param output_path: Path where the output file will be written.
    :param key: Integer key in the range 0–255.
    :raises ValueError: If key is out of range.
    :raises FileNotFoundError: If input file does not exist.
    """
    if not (0 <= key <= 255):
        raise ValueError("Key must be an integer between 0 and 255")

    in_path = Path(input_path)
    if not in_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    out_path = Path(output_path)

    # Stream the file in chunks so it works for large files as well.
    with in_path.open("rb") as f_in, out_path.open("wb") as f_out:
        while True:
            chunk = f_in.read(4096)
            if not chunk:
                break
            xored = bytes(b ^ key for b in chunk)
            f_out.write(xored)
