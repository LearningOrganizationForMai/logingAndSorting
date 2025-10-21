import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="selection_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def selection_sort_generator(arr):
    arr = list(arr)
    n = len(arr)
    for i in range(n):
        lowest_value_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[lowest_value_index]:
                lowest_value_index = j
        arr[i], arr[lowest_value_index] = arr[lowest_value_index], arr[i]
        yield arr.copy()
    yield "finish"

nums = [random.randint(1, 50) for _ in range(15)]
logging.info(f"Исходный массив: {nums}")
timeStarting = time.time()
visualize_sorting(selection_sort_generator, nums, title="Selection Sort")
timeFinish = time.time()
logging.info(f'Время выполнение всего кода: {timeFinish - timeStarting}')