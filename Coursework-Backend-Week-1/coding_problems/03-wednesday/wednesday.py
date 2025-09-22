def is_valid(s: str) -> bool:
    """Returns if a string opens and closes brackets correctly."""

    brackets = {
        "(": ")",
        "{": "}",
        "[": "]"
    }

    found_list = []

    for char in s:
        if char in brackets.keys():
            found_list.append(char)  # Add opening brackets to list
        elif char in brackets.values():
            if len(found_list) == 0:
                return False  # If only closing brackets

            if char != brackets.get(found_list.pop()):
                return False  # If not correct closing bracket

    if len(found_list) > 0:  # List should be empty if all brackets closed successfully
        return False
    return True
