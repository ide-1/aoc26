from collections import Counter
import math

with open("input.txt") as file:
    input = file.read()
    input = input.splitlines()

num_input = []

for i in input:
    num_input.append(int(i))

input_dict = Counter(num_input)
sorted_dict = dict(sorted(input_dict.items(), key=lambda item: item[1], reverse = True))

three_list = list(sorted_dict)[-3:]
print(three_list)
res = math.prod(three_list)
print(res)