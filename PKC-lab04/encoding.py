#Kubra CAKICI
#functions for this file: text_to_blocks, blocks_to_text, validate_plaintext, validate_ciphertext


def text_to_blocks(plaintext, block_size):
    # Convert plaintext to blocks of specified size
    blocks = []
    for i in range(0, len(plaintext), block_size):
        block = plaintext[i:i + block_size]
        blocks.append(block)
    return blocks

def blocks_to_text(blocks):
    # Convert blocks back to plaintext
    return ''.join(blocks)

def validate_plaintext(plaintext):
    # Validate plaintext (e.g., check if it's not empty)
    return isinstance(plaintext, str) and len(plaintext) > 0

def validate_ciphertext(ciphertext):
    # Validate ciphertext (e.g., check if it's not empty)
    return isinstance(ciphertext, str) and len(ciphertext) > 0  
