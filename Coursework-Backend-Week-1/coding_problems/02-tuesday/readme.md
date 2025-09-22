# Length of Last Word

## Part 1

Given a string `s` consisting of words and spaces, return the length of the last word in the string.

A word is a maximal substring consisting of non-space characters only.

## Part 2

Now consider the performance of what you wrote in Part 1

- If you're us `split()` (i.e. splitting on spaces) you're using twice the amount of memory you need to.
- If you're doing `list[::-1]` (i.e. reversing a list) you're using twice the amount of memory you need to.
- If you're iterating from the start, you're counting ~10000 chars without needing to
- If you're editting and making lots of strings, this will use lots of memory
- etc

Re-write your code to try to use the least memory and time as possible

## Examples

**Example 1:**

Input: `s = "Hello World"`

Output: `5`

Explanation: The last word is "World" with length 5.

**Example 2:**

Input: `s = " fly me to the moon "`

Output: `4`

Explanation: The last word is "moon" with length 4.

**Example 3:**

Input: `s = "luffy is still joyboy"`

Output: `6`

Explanation: The last word is "joyboy" with length 6.

## Constrains

`1` <= `len(s)` <= `10^4`

`s` consists of only English letters and spaces `' '`.

There will be at least one word in `s`.
