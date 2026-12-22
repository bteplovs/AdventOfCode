
import math

class Heap:
    def __init__(self):
        self._heap = []

    def _perc_down(self, i):
        while 2 * i + 1 < len(self._heap):
            sm_child = self._get_min_child(i)
            if self._heap[i] > self._heap[sm_child]:
                self._heap[i], self._heap[sm_child] = (
                    self._heap[sm_child],
                    self._heap[i],
                )
            else:
                break
            i = sm_child

    def _get_min_child(self, i):
        if 2 * i + 2 > len(self._heap) - 1:
            return 2 * i + 1
        if self._heap[2 * i + 1] < self._heap[2 * i + 2]:
            return 2 * i + 1
        return 2 * i + 2

    def heapify(self, not_a_heap):
        self._heap = not_a_heap[:]
        i = len(self._heap) // 2 - 1
        while i >= 0:
            self._perc_down(i)
            i = i - 1

def read_input(filename):
    with open(filename, "r") as file:
        result = []
        for line in file:
            result.append(int(line))

        return result
            
def get_code(filename):
    heap = Heap()
    heap.heapify(list(set(read_input(filename))))
    return math.prod(heap._heap[:3])
    


print(get_code('input.txt'))


