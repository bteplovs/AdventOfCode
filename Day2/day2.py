class Robot():
   
    def __init__(self, filename):
        self.input = list(filename)
        self.mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
       
    def compute(self):
        final_result = 0
       
        current = 0

        while self.input:
           
            #eval greatest move
            greatest_index = 0
           
            ######### greedy selection
            greatest_distance = 0
            for j in range(len(self.input)):
                #print(self.input[j])
                target = (self.mapping[self.input[j]] - current) % 6
                result = target if target != 0 else 6
                #print(result)
                if result >= greatest_distance:
                    greatest_distance = result
                    greatest_index = j
            ######### end
            #print(f" the greatest distance {greatest_distance}")
            #print(f" the greatest distance {self.input[greatest_index]}")
           
            target = self.mapping[self.input[greatest_index]]
            #print(f"i am target {self.mapping[self.input[greatest_index]]}")
            distance = (target - current) % 6
            # call me nuts
            if distance == len("roygbv") - 6:
                final_result += 6
            else:
                final_result += distance

            self.input.remove(self.input[greatest_index])
            current = target
       
        return final_result
   
   

def main():
    robot = Robot("rybryb")
    print(robot.compute()) # 15 16
   
    robot1 = Robot("vrvbvg")
    print(robot1.compute()) # 15 16
   
    robot2 = Robot("groovyyoyo")
    print(robot2.compute()) # 15 16
   
    robot3 = Robot("roygbvroygbvroygbv")
    print(robot2.compute()) # 15 16
   
    robot4 = Robot("wdadwadwa")
    print(robot4.compute()) # 15 16
   
main()