"""Converts a Camel case string into Kebab case."""

import string


def kebabize(st: str) -> str:
    """Returns a Kebab case string given a Camel case string"""
    output = ""
    for char in st:
        if char in string.ascii_uppercase:
            output += "-" + char.lower()
        elif char in string.ascii_lowercase:
            output += char

    if output:
        if output[0] == "-":
            output = output[1:]

    return output
