from sqlite3 import Connection, connect

t9_map = {
    "A": "2", "B": "2", "C": "2",
    "D": "3", "E": "3", "F": "3",
    "G": "4", "H": "4", "I": "4",
    "J": "5", "K": "5", "L": "5",
    "M": "6", "N": "6", "O": "6",
    "P": "7", "Q": "7", "R": "7", "S": "7",
    "T": "8", "U": "8", "V": "8",
    "W": "9", "X": "9", "Y": "9", "Z": "9"
}


def find_phone_number(name: str):
    last_name = name.strip().split()[-1].upper()
    return ''.join(t9_map.get(char, '') for char in last_name if char.isalpha())


def name_to_number_list(conn: Connection):

    cur = conn.cursor()

    query = """
        SELECT name, phone
        FROM customers
    """

    cur.execute(query)

    results = cur.fetchall()

    return results


if __name__ == "__main__":
    conn = connect("noahs.sqlite")
    people_list = name_to_number_list(conn)

    for person in people_list:
        # print(find_phone_number(person[0]), person[1].replace("-", ""))
        if find_phone_number(person[0]) == person[1].replace("-", ""):
            print(person[1].replace("-", ""))
