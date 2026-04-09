import string
import random

#БУКВЫ И ЦИФРЫ 
Letters = list(string.ascii_letters)
Numbers = [0, 1, 2, 3, 4, 5, 6, 7, 9]

def RandomSymbol():
    choice = random.randint(0, 2)

    return random.choice(Numbers) if choice == 0 else random.choice(Letters)

print(Letters)
