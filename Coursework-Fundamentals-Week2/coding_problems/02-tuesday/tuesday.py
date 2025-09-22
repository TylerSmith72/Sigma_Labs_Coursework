def multi_table(number: int) -> str:
    output = ""
    for i in range(10):
        output += f'{i+1} * {number} = {(i+1)*number}'
        if i != 9:
            output += "\n"
    return output


print(multi_table(5))
