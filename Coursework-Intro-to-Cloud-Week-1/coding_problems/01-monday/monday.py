def wave(people: str) -> list[str]:
    result = []

    for i in range(len(people)):

        if people[i] == ' ':
            continue

        word = people[:i]
        word += people[i].upper()
        word += people[i+1:]

        result.append(word)

    return result
