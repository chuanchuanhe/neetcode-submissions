def add_two_numbers() -> int:
    string_input = input()
    input_list = string_input.split(",")
    answer = 0
    for element in input_list:
        answer += int(element)
    return answer 

# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
