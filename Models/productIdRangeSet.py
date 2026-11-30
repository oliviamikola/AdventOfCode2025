from .productIdRange import ProductIdRange
from Constants.filenames import DAY02_SMALL_DATA, DAY02_LARGE_DATA

class ProductIdRangeSet:
    def __init__(self, fileName = DAY02_SMALL_DATA):
        self._currentRangeLocation: int = -1

        self.productIdRanges = []
        with open(fileName, "r") as productIdRangeFile:
            for line in productIdRangeFile:
                ranges = line.split(",")

                for r in ranges:
                    self.productIdRanges.append(ProductIdRange(r))

