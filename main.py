import art

alphabet = list("abcdefghijklmnopqrstuvwxyz")
round_num = 0

def caesar(text, shift, direction):
    output_text = ""

    shift %= len(alphabet)

    # reverse shift once if decoding (NOT inside the loop)
    if direction == "decode":
        shift *= -1

    for ch in text:
        # keep spaces as-is so you can write multiple words
        if ch == " ":
            output_text += " "
        # shift only letters
        elif ch in alphabet:
            shifted_position = (alphabet.index(ch) + shift) % len(alphabet)
            output_text += alphabet[shifted_position]
        # keep anything else (numbers/symbols) unchanged
        else:
            output_text += ch

    return output_text


restart = "r"
while restart == "r":
    print(art.logo)
    round_num += 1
    print(f"You are starting round #{round_num}")

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    result = caesar(text, shift, direction)
    print(f"Here is the {direction}d result: {result}")

    restart = input("Type 'r' to restart the program. Type 'e' to end the program:\n").lower()

print("Game Over!")




