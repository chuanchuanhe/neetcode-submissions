from typing import List

def read_integers() -> List[int]:
    number_string = input()
    string_list = number_string.split(",")
    answer = []
    for element in string_list:
        answer.append(int(element))
    return answer

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
