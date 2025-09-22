def missing_number(nums: list[int]) -> int:
    sorted_nums = sorted(nums)

    for i in range(len(sorted_nums) + 1):
        if i not in sorted_nums:
            return i
