class Robot():
   
    def __init__(self, filename):
        self.input = list(filename)
        self.mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
       
    def compute(self):
        result = 0
       
        current = 0

        i = 0
        while i < len(self.input):
            target = self.mapping[self.input[i]]
            distance = (target - current) % 6
            # call me nuts
            if distance == len("roygbv") - 6:
                result += 6
            else:
                result += distance
            current = self.mapping[self.input[i]]
            i += 1
       
        return result
   
   

def main():
    robot = Robot("rybryb")
    print(robot.compute())
   
   
main()