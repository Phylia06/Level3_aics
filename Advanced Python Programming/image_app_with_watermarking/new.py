def addContact (name, numbers):
    if name not in Contacts:
        Contacts[name]=numbers
    else:
        existing_num= contacts[name]
        existing_num.extends(numbers)
        contact[name]=existing_num


def passit (text):
    word= text.split(' ')
    unique=set(word)
    return list(unique)
    
def get_unique (sentence):
    words= sentence.split(' ')
    get_unique= list(set(words))
    return [0] if get_unique else None # the aim of the function is to return the variable which has been assigned a sentence or text
                                       # to be returned but will not return words that came more than one time
#dictionary are for keys and values.

# function that takes string that checks if a word is a palindrome
def is_palindrome(word):
    reversed == word[::-1]

    if(reversed==)
