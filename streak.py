def longest_increasing_streak(nums: list[int]) -> dict:

    if len(nums) < 2:
        return {"length": 0, "streak": []}

    best = []
    current = [nums[0]]

    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current.append(nums[i])
        else:
            if len(current) > len(best):
                best = current
            current = [nums[i]]

    # проверка последней серии
    if len(current) > len(best):
        best = current

    if len(best) < 2:
        return {"length": 0, "streak": []}

    return {
        "length": len(best),
        "streak": best
    }