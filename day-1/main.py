import math

def solve_day_1(data):
    pos = 50
    result_1 = 0
    result_2 = 0
    direction = {'L': -1, 'R': 1}

    for element in data:
        diff = direction[element[0]] * int(element[1:])
        final_pos = pos + diff

        result_2 += abs(math.floor(final_pos / 100)) + (diff < 0) * (int(final_pos % 100 == 0) - int(pos == 0))

        pos = (pos + diff) % 100
        result_1 += (pos == 0)

    return result_1, result_2

def get_input():
    # with open("input-toy.txt") as f:
    with open("input-real.txt") as f:
        return f.read().strip().split("\n")

def main():
    data = get_input()
    result = solve_day_1(data)
    print(f"Day 1 Result: {result}")

if __name__ == "__main__":
    main()
