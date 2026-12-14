test_dict = {'codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'coding': 1}
print("the original dictionary: " + str(test_dict))

A = int(input("Enter your number: "))
res = 0
for key in test_dict:
    if test_dict[key] == A:
        res = res + 1


print("the frequency of A is: " + str(res))