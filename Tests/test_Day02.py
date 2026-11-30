from Constants.filenames import DAY02_SMALL_DATA, DAY02_LARGE_DATA
from Day02.Day02_Implementation import Day02

def test_small_part01():
    day = Day02(DAY02_SMALL_DATA)
    assert day.part01() == 1227775554

def test_large_part01():
    day = Day02(DAY02_LARGE_DATA)
    assert day.part01() == 30599400849

def test_small_part02():
    day = Day02(DAY02_SMALL_DATA)
    assert day.part02() == 4174379265

def test_large_part02():
    day = Day02(DAY02_LARGE_DATA)
    assert day.part02() == 46270373595

    