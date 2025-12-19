import math

def find_invalid_ids_brute_force(start, end):
    invalid_ids_sum_set = set()
    for digit_count in range(len(str(start)), len(str(end))+1):
        for repeat_num in range(2, digit_count+1):
            curr_start = start
            curr_end = end
            if digit_count > len(str(start)):
                curr_start = 10**(digit_count-1)
            if digit_count < len(str(end)):
                curr_end = 10**(digit_count+1) - 1
            if digit_count % repeat_num != 0:
                continue

            part_size = digit_count // repeat_num
            start_part_1 = int(str(curr_start)[:part_size])
            end_part_1 = int(str(curr_end)[:part_size])

            for candidate_part in range(start_part_1, end_part_1+1):
                candidate = int(str(candidate_part) * repeat_num)
                if curr_start <= candidate <= curr_end:
                    invalid_ids_sum_set.add(candidate)

    return sum(invalid_ids_sum_set)

def find_invalid_ids(start, end):
    invalid_ids_sum = 0

    for digit_count in range(len(str(start)), len(str(end))+1):
        repeat_num = 2

        curr_start = start
        curr_end = end

        if digit_count > len(str(start)):
            curr_start = 10**(digit_count-1)
        if digit_count < len(str(end)):
            curr_end = 10**(digit_count+1) - 1
        
        if digit_count % repeat_num != 0:
            continue

        part_size = digit_count // repeat_num
        start_part_1 = int(str(curr_start)[:part_size])
        end_part_1 = int(str(curr_end)[:part_size])

        first_possible_option = int(str(start_part_1) * repeat_num)
        if curr_start <= first_possible_option <= curr_end:
            invalid_ids_sum += first_possible_option

        last_possible_option = int(str(end_part_1) * repeat_num)
        if first_possible_option != last_possible_option and curr_start <= last_possible_option <= curr_end:
            invalid_ids_sum += last_possible_option

        start_part_1 += 1
        end_part_1 -= 1

        if end_part_1 >= start_part_1:
            total_sum = (end_part_1 + start_part_1) * (end_part_1 - start_part_1 + 1) // 2
            multiplier = sum(10**i for i in range(0, digit_count, part_size))
            total_sum = total_sum * multiplier
            invalid_ids_sum += total_sum

    return invalid_ids_sum

def solve_day(data):
    result_1 = 0
    result_2 = 0
    
    for item in data:
        range_start, range_end = item.split('-')
        result_1 += find_invalid_ids(int(range_start), int(range_end))
        result_2 += find_invalid_ids_brute_force(int(range_start), int(range_end))

    return {'result_1': result_1, 'result_2': result_2}

def get_input():
    # with open("input-toy.txt") as f:
    with open("input-real.txt") as f:
        return f.read().strip().split(",")

def main():
    data = get_input()
    result = solve_day(data)
    print(f"Results: {result}")

if __name__ == "__main__":
    main()
