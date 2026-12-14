class MinStack:

    def __init__(self):
        self.myList = []
        

    def push(self, val: int) -> None:
        self.myList.append(val) 
        

    def pop(self) -> None:
        self.myList.pop()

    def top(self) -> int:
        return self.myList[-1] 
        

    def getMin(self) -> int:
        return min(self.myList)
