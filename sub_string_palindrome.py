input_str = input("\nEnter the string :\t")

def is_palindrome(word):
    i=0
    j = len(word) -1
    while i < j :
        if word[i].lower() != word[j].lower():
            return False
        i+=1
        j-=1
    return  True

def find_palindrome(input_str):
    palindrome = []
    words = input_str.split()
    for word in words:
        clear_str = word.strip("!@#$%^&*()_+=<>?/""'")
        if len(clear_str) > 1 and is_palindrome(clear_str):
            palindrome.append(word)
    return palindrome
ret = find_palindrome(input_str)
print(ret)