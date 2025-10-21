import random
import time
import logging
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="bubble_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def bubble_sort(nums):
    nums = list(nums)
    swapped = True
    while swapped:
        swapped = False
        for i in range(len(nums) - 1):
            yield nums.copy()
            if nums[i] > nums[i + 1]:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
                swapped = True
    yield nums.copy()
    yield "finish" 

nums = [random.randint(1, 50) for _ in range(15)]
logging.info(f"Исходный массив: {nums}")
timeStarting = time.time()
visualize_sorting(bubble_sort, nums, title="Bubble Sort")
timeFinish = time.time()
logging.info(f'Время выполнение всего кода: {timeFinish - timeStarting}')