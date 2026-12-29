
class TreeSweeper():

    def __init__(self, input_file):
        self.input = self.get_inputs(input_file)

    def get_inputs(self, input_file):
        with open(input_file, "r") as file:
            return file.readlines()

    def _create_tree_mapping(self):
        return


    def compute_num_squares(self):
        print(self.input)

def main():
    treeSweeper = TreeSweeper("input.txt")
    print(treeSweeper.compute_num_squares())


main()
