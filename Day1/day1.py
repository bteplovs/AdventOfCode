
import math


class Gizmo:
    def __init__(self, input_file):
        self.inputs = self.get_inputs(input_file)

    def get_inputs(self, input_file):
        with open(input_file, "r") as file:
            result = []
            for line in file:
                result.append(int(line))
    
            return result

    def get_most_common(self, count):
        dic = {}
        for input in self.inputs:
            if input not in dic:
                dic[input] = 1
            else:
                dic[input] += 1

        top_three = [x for x, y in sorted(dic.items(), key=lambda item: item[1], reverse=True)][:count]
        return math.prod(top_three)


def read_input(filename):
    with open(filename, "r") as file:
        result = []
        for line in file:
            result.append(int(line))

        return result

def main():
    gizmo = Gizmo('input.txt')
    print(gizmo.get_most_common(3))

main()
