

from embedding import find_similiarity


input1 = input("give input: ")
input2 = input("give 2nd input: ")
similiarity = find_similiarity(input1, input2)
print(print(f"cosine similiarity is : {similiarity}"))