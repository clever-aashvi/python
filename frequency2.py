K = int(input("Enter your frequency number(enter 1,2, or 3): "))

test_dict = {'codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'coding': 1}
print("the original dictionary: " + str(test_dict))

if K == 1: 
    res = 0
    for key in test_dict:
        if test_dict[key] == K:
            res = res + 1



if K == 2: 
    res = 0
    for key in test_dict:
        if test_dict[key] == K:
            res = res + 1



if K == 3: 
    res = 0
    for key in test_dict:
        if test_dict[key] == K:
            res = res + 1


print("the frequency of K is: " + str(res))
