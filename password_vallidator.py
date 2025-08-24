pass_word = input("Enter password : \n")

special_characters = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "-", "+", "<", ">"]


def validate_password(pass_word):
    is_digit_found = False
    special_char_found = False
    is_upper = False
    is_lower = False
    length = len(pass_word)
    if length < 8:
        print("Password at least contain 8 characters\n")
        return False
    for char in pass_word:
        if char in special_characters:
            special_char_found = True
            break
    if not special_char_found:
        print("Password at least contain 1 special characters\n")
        return False
    for char in pass_word:
        if char.isdigit():
            is_digit_found = True
    if not is_digit_found:
        print("Password at least contain 1 number\n")
        return False
    for char in pass_word:
        if char.isupper():
            is_upper = True
    if not is_upper:
        print("Password at least contain 1 upper case letter\n")
        return False
    for char in pass_word:
        if char.islower():
            is_lower = True
    if not is_lower:
        print("Password at least contain 1 lower case letter\n")
        return False
    return True


ret = validate_password(pass_word)

if ret:
    print("\nPassword successfully created\n")
