first = "aab"
second = "ab"

def is_anagram(one,two):
    one_dict = {}

    if(len(one)!=len(two)):
        return False
    else:
        for letter in one:
            one_dict[letter] = one_dict.get(letter,0)+1
        for letter in two:
            var = one_dict.get(letter,0)
            if var == 0:
                return False
            elif var == 1:
                one_dict.pop(letter)
            else:
                one_dict[letter] = one_dict[letter]-1
        if len(one_dict)>1:
            return False
        else:
            return True

print (is_anagram(first,second))
