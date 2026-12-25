#baseA (i dont care about the name)
#encodes text into 'A'
from string import ascii_letters, ascii_lowercase


def encode(text):
    if not text or any(c not in ascii_letters for c in text):
        raise ValueError("type english letters only")
    return "".join("a" * (ascii_lowercase.index(c) + 1) + "." for c in text.lower())


def decode(code):
    if not code.endswith("."):
        raise ValueError("the text must end with .")
    parts = code[:-1].split(".")
    if any(not 1 <= len(p) <= 26 or p.strip("a") for p in parts):
        raise ValueError("each part must be 1 to 26 'a's")
    return "".join(ascii_lowercase[len(p) - 1] for p in parts)


choice = input("1. encode\n2. decode\n")
if choice == "1":
    print(encode(input("type 'ENGLISH' text to encode (output is lowercase)\n")))
elif choice == "2":
    print(decode(input("type text to decode (example:aaa.aaaaa.aa.)\n")))
else:
    raise ValueError("wrong input")
