spam = ['apples', 'bananas', 'tofu', 'cats']

def stringy(list1):
    sentence = ''
    n = len(list1)
    for i in range(n):
        if i < (n -1):
            sentence += list1[i] + ', '

        else:
            sentence += 'and ' + list1[i]

    print(sentence)

stringy(spam)

def stringy2(lst):
    print(', '.join(lst[:-1]) + ', and ' + lst[-1])

stringy2(spam)
