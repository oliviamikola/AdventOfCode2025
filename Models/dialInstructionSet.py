from .dialInstruction import DialInstruction

class DialInstructionSet:
    def __init__(self, fileName = "Day01\Data\day01_large.txt"):
        self._instructions: list[DialInstruction] = []
        self._currentInstruction: int = 0

        with open(fileName, "r") as dialInstructionFile:
            for line in dialInstructionFile:
                dialInstruction = DialInstruction(line)
                self._instructions.append(dialInstruction)

    def getCurrent(self) -> DialInstruction:
        if self._currentInstruction >= len(self._instructions):
            return None

        instruction = self._instructions[self._currentInstruction]
        self._currentInstruction += 1

        return instruction
    
    def resetInstructions(self) -> None:
        self._currentInstruction = 0

    def __str__(self):
        return str(self._instructions)
    
    def __repr__(self):
        return self.__str__()