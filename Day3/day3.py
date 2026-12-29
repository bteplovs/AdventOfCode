
class TreeSweeper():

    def __init__(self, input_file):
        self.input = self.get_inputs(input_file)

    def get_inputs(self, input_file):
        with open(input_file, "r") as file:
            return file.readlines()

    def _create_tree_set(self):

        print(self.input)
        print(self.input[0])

        tree_set = set()

        for i in range(len(self.input)): # each row
            for j in range(len(self.input[0]) - 1): # each col
                if self.input[i][j] == "#":
                    tree_set.add((i, j))

        print(tree_set)
        return tree_set

    def compute_num_squares(self):
        tree_set = self._create_tree_set()
        

def main():
    treeSweeper = TreeSweeper("input2.txt")
    print(treeSweeper.compute_num_squares())


main()
