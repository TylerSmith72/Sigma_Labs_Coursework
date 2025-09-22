import string


def is_valid_square(side_lengths: list[int]) -> bool:
    """Returns if the side_lengths form a valid square."""

    if len(side_lengths) != 4:
        return False

    for v in side_lengths:
        if v == 0:
            return False
        elif v != side_lengths[0]:
            return False
        elif type(v) != int:
            return False

    return True


def count_words(sentence: str) -> int:
    """Return the number of words in a given string."""
    if type(sentence) != str:
        return TypeError

    words = sentence.split(" ")
    found_words = []

    for word in words:
        found_word = ""
        for letter in word:
            if letter in string.ascii_letters:
                found_word += letter
        if found_word != "":
            found_words.append(found_word)

    print(found_words)

    return len(found_words)


if __name__ == "__main__":
    pass
