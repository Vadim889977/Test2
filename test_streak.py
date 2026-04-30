from streak import longest_increasing_streak


def test_normal_case():
    nums = [1, 3, 2, 5, 8, 4, 7]
    result = longest_increasing_streak(nums)

    assert result["length"] == 3
    assert result["streak"] == [2, 5, 8]


def test_empty():
    assert longest_increasing_streak([]) == {"length": 0, "streak": []}


def test_single_element():
    assert longest_increasing_streak([5]) == {"length": 0, "streak": []}


def test_all_decreasing():
    assert longest_increasing_streak([5, 4, 3, 2]) == {"length": 0, "streak": []}


def test_equal_elements():
    assert longest_increasing_streak([3, 3, 3]) == {"length": 0, "streak": []}