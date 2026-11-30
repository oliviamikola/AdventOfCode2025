from .dialDirection import DialDirection

class DialInstruction:
    def __init__(self, stringInstruction: str):
        self.direction: DialDirection = DialDirection(stringInstruction[0].upper())
        self.ticks: int = int(stringInstruction[1:].strip())

    def __str__(self):
        return f"{self.direction.value}{self.ticks}"
    
    def __repr__(self):
        return self.__str__()