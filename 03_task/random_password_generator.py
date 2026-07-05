import random
capital_letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"] + capital_letters
numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "+", "-", "=", "[", "]", "{", "}", "|", ";", ":", ",", "<", ".", ">", "?"]
print("|=========RANDOM PASSWORD GENERATOR=========|")
print("|===========================================|\n")    
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
password_list = []
for char in range(1, nr_letters + 1):
    random_char = random.choice(letters)
    password_list.append(random_char)   
for char in range(1, nr_symbols + 1):
    random_char = random.choice(symbols)
    password_list.append(random_char)
for char in range(1, nr_numbers + 1):
    random_char = random.choice(numbers)
    password_list.append(random_char)
random.shuffle(password_list)
password = "".join(password_list)
print(f"Your generated password is: {password}")