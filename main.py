import art
print(art.logo)
round = 0

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

number = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17"]
symbol = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")"]
space = " "
# These are for error handling.


def caesar(shift):
    output_text = ""

    for letter in text:
        if direction == "decode":
            shift *= -1
        if text in space or text in number or text in symbol:
            print("You have entered an invalid input. Please try again.")
        else:
            shifted_position = alphabet.index(letter) + shift
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]

    if output_text:
        print(f"Here is the {direction}d result: {output_text}")


restart = ""

while restart == "r" or not restart:
    print(art.logo)
    round += 1
    print("You are starting round #" + str(round))

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(shift)
    restart = input("Type 'r' to restart the program. Type 'e' to end the program.").lower()
if restart == "e":
    print("Game Over!")




