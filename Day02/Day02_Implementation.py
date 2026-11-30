from Models.productIdRangeSet import ProductIdRangeSet
from Models.productIdRange import ProductIdRange
from Constants.filenames import DAY02_SMALL_DATA, DAY02_LARGE_DATA

class Day02:
    def __init__(self, fileLocation=DAY02_SMALL_DATA):
        self.productIdRanges: ProductIdRangeSet = ProductIdRangeSet(fileLocation)

        self._duplciatedProductIds: list[str] = []
        self._repeatedProductIds: set[int] = set()

        for productRange in self.productIdRanges.productIdRanges:
            self._getDuplicatingValuesInRange(productRange)
            self._getRepeatingValuesInRange(productRange)

    def _getDuplicatingValuesInRange(self, productIdRange: ProductIdRange) -> None:
        duplicatedBitLengthLow = len(productIdRange.startOfRangeStr) // 2
        duplicatedBitLengthHigh = len(productIdRange.endOfRangeStr) // 2

        lowMirrorValue = "1" + ("0" * (duplicatedBitLengthLow - 1))
        highMirrorValue = "9" * duplicatedBitLengthHigh

        for productIdBit in range(int(lowMirrorValue), int(highMirrorValue) + 1):
            productIdBitStr = str(productIdBit)
            fullProductId = productIdBitStr * 2

            if productIdRange.startOfRangeInt <= int(fullProductId) <= productIdRange.endOfRangeInt:
                self._duplciatedProductIds.append(fullProductId)
    
    def _getRepeatingValuesInRange(self, productIdRange: ProductIdRange) -> None:

        highHalfwayDigitCount = len(productIdRange.endOfRangeStr) // 2

        for productId in range(productIdRange.startOfRangeInt, productIdRange.endOfRangeInt + 1):
            if productId < 10:
                # productId is in the single digits, cannot repeat twice if only one digit
                continue

            for repeatLength in range(1, highHalfwayDigitCount + 1):
                productIdStr = str(productId)

                if len(productIdStr) % repeatLength == 0:  # Checks that the repeated segment evenly fits in the provided id
                    # check if segment is repeated throughout id

                    repeatSegment = productIdStr[:repeatLength]
                    numberOfRepeats = len(productIdStr) // repeatLength

                    repeatedProductId = int(repeatSegment * numberOfRepeats)

                    if repeatedProductId == productId:
                        self._repeatedProductIds.add(productId)
                        break  # Don't duplicate the productId, it can only count once

    def part01(self):
        return sum(map(int, self._duplciatedProductIds))

    def part02(self):
        return sum(self._repeatedProductIds)