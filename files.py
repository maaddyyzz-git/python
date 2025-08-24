def word_count (file):
    p_file = open (file, "r")
    word = sum(len(line.split()) for line in p_file)
    p_file.close()
    return word

def line_count (file):
    p_file = open (file, "r")
    lines_count = sum(1 for _ in p_file)
    p_file.close()
    return lines_count

def char_count (file):
    p_file = open(file,"r")
    ch_count = sum(len(line) for line in p_file)
    p_file.close()
    return ch_count

f = open ("sample.txt","w")
f.write("Welcome to python file handling")
f.close()

w_count = word_count("sample.txt")
l_count = line_count("sample.txt")
c_count = char_count("sample.txt")

print("Number of word :\t",w_count)
print("Number of lines :\t",l_count)
print("Number of characters :\t",c_count)