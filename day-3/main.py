import math

def solver1(batteries, num_of_batteries=2):
    max_charge_digits = [0 for _ in range(num_of_batteries)]
    for i in range(len(batteries)):
        if i != len(batteries) - 1 and int(batteries[i]) > max_charge_digits[0]:
            max_charge_digits[0] = int(batteries[i])
            max_charge_digits[1] = 0
        else:
            max_charge_digits[1] = max(int(batteries[i]), max_charge_digits[1])

    # print(max_charge_digits)
    return max_charge_digits[0] * 10 + max_charge_digits[1]

def solver2(batteries, num_of_batteries=2):
    max_charge_digits = [0 for _ in range(num_of_batteries)]
    start_check_ind = 0
    invalidated_index = 0
    for i in range(len(batteries)):
        for j in range(start_check_ind, num_of_batteries):
            if invalidated_index == j or int(batteries[i]) > max_charge_digits[j]:
                max_charge_digits[j] = int(batteries[i])
                invalidated_index = j+1
                if batteries[i] == 9:
                    start_check_ind += 1
                break

        start_check_ind = max(start_check_ind, i-len(batteries)+num_of_batteries+1)

    res = int(''.join(str(x) for x in max_charge_digits))
    print(res)
    return res

def solve_day(data):
    result_1 = 0
    result_2 = 0

    for batteries in data:
        result_1 += solver1(batteries)
        result_2 += solver2(batteries, 12)

    # print(data)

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
