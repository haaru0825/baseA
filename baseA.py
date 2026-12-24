#baseA (i dont care about the name)
#encodes text into 'A'
#95% human written yay
import string

i = 0
encoderesult = 0
decoderesult = 0

result = {}

lower = list(string.ascii_lowercase)

choose = input("1. encode\n2. decode\n")
if choose == str(1):
    print("it wont encode upper alphabet")
    text = input("type 'ENGLISH' text to encode\n")
    if bool(text) and all(c in string.ascii_letters for c in text) == True: #ai generated fuck
        text = text.lower()    
        for i in range(len(text)):
            encoderesult = str(encoderesult) + "a" * int(lower.index(text[i]) + 1)
            encoderesult = str(encoderesult) + "."
        encoderesult = encoderesult[1:]
        print (encoderesult)
    else:
        raise ValueError("there are other things")

elif choose == str(2):
    text = input("type text to decode (example:aaa.aaaaa.aa.)\n")
    is_valid = all(c in {'a', '.'} for c in text) #this line is ai generated lol
    if is_valid == True:
        if text:
            if text[-1] == ".":
                textlist = text.split(".")
                for y in range(text.count(".")):
                    if len(textlist[y]) > 26:
                        raise ValueError("there are more than 26 'a's")
                    if len(textlist[y]) == 0: #ai
                        raise ValueError("there is an empty part")
                for i in range(text.count(".")):
                    decoderesult = str(decoderesult) + (lower[len(textlist[i]) - 1])
                decoderesult = decoderesult[1:]
                print (decoderesult)


            else:
                raise ValueError("the text doesnt end with .")
        else:
            raise ValueError("there is nothing")
    else:
        raise ValueError("there are other things")

else:
    raise ValueError("wrong input")