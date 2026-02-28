# def find_longest_string(strings):
#     longest = ""
#     for string in strings:
#         if len(string) > len(longest):
#             longest = string
#     return longest

# def find_shortest_string(strings):
#     shortest = strings[0]
#     for string in strings:
#         if len(string) < len(shortest):
#             shortest = string
#     return shortest

def longest_or_shortest(my_list, find_longest):
    result = my_list[0]
    for name in my_list:
        if find_longest:
            if len(name) > len(result):
                result = name
            else:
                  if len(name) < len(result):
                    result = name
    return result

my_list = ['Mariama  fbybyhjj', 'Francisco Cisco', 'Ralp', 'Roland' 'Mairamou', 'Balthaazar Le roi', 'Ateba']

print(longest_or_shortest(my_list, True))