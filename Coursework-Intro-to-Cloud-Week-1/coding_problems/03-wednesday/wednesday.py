def meeting(s: str) -> str:
    names = {}

    people = s.split(';')

    for full_name in people:
        names[full_name.split(':')[1].upper()] = full_name.split(':')[
            0].upper()

    names = dict(sorted(names.items()))

    print(names)

    output = ''

    for i in names:
        output += '(' + i + ', ' + names[i] + ')'

    print(output)
    return output
