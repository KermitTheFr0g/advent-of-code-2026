import csv

def get_input() -> list:
    ids = []
    with open("./input.csv", "r") as input_file:
        data = csv.reader(input_file)
        for row in data:
           ids.append(int(row[0]))
    return ids

def count(ids: list) -> dict:
    counts = dict()
    for i in ids:
        counts[i] = counts.get(i, 0) + 1

    return counts

def top3_ids(ids: dict) -> list:
    sorted_list = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))
    print(sorted_list)
    top3 = list(sorted_list.keys())[:3]
    return top3

def calc(top3: list) -> int:
    return top3[0] * top3[1] * top3[2]

def main(ids: list):
    ids_count = count(ids)
    top3 = top3_ids(ids_count)
    print(calc(top3))


if __name__ == "__main__":
    ids = get_input()
    main(ids)
