from Constants.filenames import DAY01_SMALL_DATA, DAY01_LARGE_DATA
from Day01.Day01_Implementation import Day01

def test_small_part01():
    day = Day01(DAY01_SMALL_DATA)
    assert day.part01() == 3

def test_large_part01():
    day = Day01(DAY01_LARGE_DATA)
    assert day.part01() == 1023

def test_small_part02():
    day = Day01(DAY01_SMALL_DATA)
    assert day.part02() == 6

def test_large_part02():
    day = Day01(DAY01_LARGE_DATA)
    assert day.part02() == 5899

    