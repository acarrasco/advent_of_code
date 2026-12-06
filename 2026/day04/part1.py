import sys

COLORS = "roygvb"
MISSING_COLOR = "?"

def parse():
    return list(map(str.strip, sys.stdin))

def chunk(barcode: str, length: int) -> Sequence[str]:
    for i in range(0, len(barcode), length):
        yield barcode[i: i+length]

def all_letters_match(letters: Sequence[str]) -> bool:
    unique = set(letters) - {MISSING_COLOR}
    return len(unique) <= 1

def all_chunks_matches(chunks: list[str]) -> bool:
    n = len(chunks[0])
    for i in range(n):
        letters = [chunk[i] if i < len(chunk) else MISSING_COLOR for chunk in chunks]
        if not all_letters_match(letters):
            return False

    return True

def barcode_instructions_length(barcode: str) -> int:
    for chunk_size in range(1, len(barcode)+1):
        if all_chunks_matches(list(chunk(barcode, chunk_size))):
            print(barcode, chunk_size)
            return chunk_size

    raise Exception(f'Invalid chunking for <{barcode}>')

def solve(barcodes: list[str]) -> int:
    return sum(barcode_instructions_length(barcode) for barcode in barcodes)

if __name__ == '__main__':
    print(solve(parse()))