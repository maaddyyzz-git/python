def is_palindrome(word):
    rev = ""
    for w in word:
        rev = w + rev
    return rev

input_ = "amma"
result = is_palindrome(input_)

print(input_)
print(result)
if result == input_ :
    print("The Input ",input_, "is palindrome")
else:
    print("The Input ", input_, "is not palindrome")