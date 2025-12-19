import math

def solve_day(data):
    result_1 = 0
    result_2 = 0

    return {'result_1': result_1, 'result_2': result_2}

def get_input():
    # with open("input-toy.txt") as f:
    with open("input-real.txt") as f:
        return f.read().strip().split("\n")

def main():
    data = get_input()
    result = solve_day(data)
    print(f"Results: {result}")

if __name__ == "__main__":
    main()
