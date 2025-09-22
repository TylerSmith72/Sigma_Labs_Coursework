"""Takes a secret code in the form of a list of numbers and a string, then decodes the message."""


def missing(nums: list[int], s: str) -> str:
    """Create message from list[int] and string"""
    nums.sort()
    stripped_string = s.strip().replace(" ", "")
    output = ""

    for num in nums:
        if num >= len(stripped_string):
            return "No mission today"
        output += stripped_string[num]

    return output.lower()
