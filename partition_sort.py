import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="quick_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def sort_generator(arr):
    arr = list(arr)
    states = [arr.copy()] 

    def partition(nums, low, high):
        pivot = nums[(low + high) // 2]
        i = low - 1
        j = high + 1
        while True:
            i += 1
            while nums[i] < pivot:
                i += 1

            j -= 1
            while nums[j] > pivot:
                j -= 1

            if i >= j:
                return j

            nums[i], nums[j] = nums[j], nums[i]
            states.append(nums.copy()) 
    def _quick_sort(items, low, high):
        if low < high:
            split_index = partition(items, low, high)
            _quick_sort(items, low, split_index)
            _quick_sort(items, split_index + 1, high)

    _quick_sort(arr, 0, len(arr) - 1)

    for state in states:
        yield state
    yield "finish"


nums = [random.randint(1, 50) for _ in range(15)]
logging.info(f"Исходный массив: {nums}")
timeStarting = time.time()
visualize_sorting(sort_generator, nums, title="Quick Sort")
timeFinish = time.time()
logging.info(f'Время выполнение всего кода: {timeFinish - timeStarting}')