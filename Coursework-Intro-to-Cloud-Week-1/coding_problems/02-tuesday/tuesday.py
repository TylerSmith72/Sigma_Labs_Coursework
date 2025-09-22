def diamond(n: int) -> str:
    if n % 2 == 0 or n < 0:
        return None

    lines = []

    spaces = int(n // 2)

    for i in range(1, n+1, 2):
        lines.append(' ' * spaces + '*' * i + '\n')
        spaces -= 1

    spaces += 2

    for i in range(n-2, 0, -2):
        lines.append(' ' * spaces + '*' * i + '\n')
        spaces += 1

    print(''.join(lines))
    return ''.join(lines)
