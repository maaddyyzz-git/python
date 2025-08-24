nums = [1,2,3,4,5,6,10,8]
target = 22
length = len(nums)
triplet = []
match = False
ret = 0
for i in range(length) :
    for j in range(i + 1, length):
        for k in range( j + 1, length) :
            if nums[i] + nums[j] + nums[k] == target :
                match = True
                break
        if match :
                break
    if match :
        break
if match :
    print("True")
else:
    print("False")