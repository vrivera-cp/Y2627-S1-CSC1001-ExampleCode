def substitute(text: str, a: str, b: str) -> str:
    output = ""

    for character in text:
        if character == a:
            output = output + b
        else:
            output = output + character

    return output

print(substitute("collect", "l", "r"))
