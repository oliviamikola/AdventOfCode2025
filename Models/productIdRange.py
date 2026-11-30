class ProductIdRange:
    def __init__(self, rangeString: str):
        rangeSplit = rangeString.split('-')
        self.startOfRangeStr: str = rangeSplit[0]
        self.endOfRangeStr: str = rangeSplit[1]

        self.startOfRangeInt: int = int(self.startOfRangeStr)
        self.endOfRangeInt: int = int(self.endOfRangeStr)