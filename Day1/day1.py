
import math


class Gizmo:
    def __init__(self, input_file):
        self.inputs = self.get_inputs(input_file)
        self.dic = {}
        self.create_freq_dic()

    def get_inputs(self, input_file):
        with open(input_file, "r") as file:
            result = []
            for line in file:
                result.append(int(line))
    
            return result

    def create_freq_dic(self):
        dic = {}
        for input in self.inputs:
            if input not in dic:
                dic[input] = 1
            else:
                dic[input] += 1
        self.dic = dic

    def get_top_or_bottom_most_count(self, count, top_most_items=True):
        count = [x for x, y in sorted(self.dic.items(), key=lambda item: item[1], reverse=top_most_items)][:count]
        return math.prod(count)

def main():
    gizmo = Gizmo('input.txt')
    print(f"top 3 most common {gizmo.get_top_or_bottom_most_count(3)}")
    print(f"bottom 3 least common {gizmo.get_top_or_bottom_most_count(3, False)}")

main()
