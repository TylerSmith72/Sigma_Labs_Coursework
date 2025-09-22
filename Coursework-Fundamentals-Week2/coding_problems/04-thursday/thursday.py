"""Thursday Coding challenge: Check char matches in string."""


def best_friend(txt: str, a: str, b: str) -> bool:
    """Check is 'a' is always followed by 'b' in a string."""
    all_correct = []
    for i, char in enumerate(txt):
        # Matches char with a
        if char == a:
            # Next char in range?
            if i+1 == len(txt):
                all_correct.append(False)
            # Matches next char with b
            elif txt[i+1] != b:
                all_correct.append(False)
            else:
                all_correct.append(True)

    if False in all_correct:
        return False
    return True
