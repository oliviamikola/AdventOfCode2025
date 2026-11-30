from Models.dialInstructionSet import DialInstructionSet
from Models.dialInstruction import DialInstruction
from Models.dialDirection import DialDirection
from Constants.filenames import DAY01_SMALL_DATA, DAY01_LARGE_DATA

class Day01:
    def __init__(self, fileLocation=DAY01_SMALL_DATA):
        self._dialLocation: int = 50
        self._dialInstructions: DialInstructionSet = DialInstructionSet(fileLocation)

        self._zeroCount, self._zeroPassCount = self._followInstructions()

    def _rotateDial(self, currentInstruction: DialInstruction) -> int:
        def _zeroPassCount(startingPosition: int, dialInstruction: DialInstruction) -> int:
            zeroPassCount = 0
            ticks = dialInstruction.ticks

            if startingPosition != 0: # Dial is not at 0
                if dialInstruction.direction == DialDirection.LEFT:
                    if ticks < startingPosition:
                        return zeroPassCount 
                    ticks -= startingPosition
                elif dialInstruction.direction == DialDirection.RIGHT:
                    if ticks < (100 - startingPosition):
                        return zeroPassCount
                    ticks -= (100 - startingPosition)

                # The last click caused the dial to point at zero
                zeroPassCount += 1

            # Dial is now at 0
            # Since every 100 clicks will land on zero again, just need to figure out how many 100s are in the remaining clicks
            zeroPassCount += abs(ticks // 100)

            return zeroPassCount

        dialStartPosition = self._dialLocation
        ticks = currentInstruction.ticks if currentInstruction.direction == DialDirection.RIGHT else -1 * currentInstruction.ticks

        unregulatedLocation = self._dialLocation + ticks
        self._dialLocation = (unregulatedLocation) % 100

        return _zeroPassCount(dialStartPosition, currentInstruction)
   
    def _followInstructions(self) -> tuple[int, int]:

        zeroCount = 0
        zeroPassCount = 0

        currentInstruction = self._dialInstructions.getCurrent()
        while currentInstruction is not None:
            singleInstructionZeroCount = self._rotateDial(currentInstruction)
            zeroPassCount += singleInstructionZeroCount

            print(f"{currentInstruction}: {self._dialLocation}, {singleInstructionZeroCount} -> {zeroPassCount}")

            zeroCount += 1 if self._dialLocation == 0 else 0

            currentInstruction = self._dialInstructions.getCurrent()

        return (zeroCount, zeroPassCount)

    def part01(self):
        return self._zeroCount

    def part02(self):
        return self._zeroPassCount
