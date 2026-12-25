#each colour has a value modulo "roygbv"

class Robot():

    def __int__(self, filename):
        self.input = self.read_input(filename)
        

    def read_input(self, filename):
        with open(filename, "r") as file:
            return file.read()

def main():
    robot = Robot("input.txt")

main()