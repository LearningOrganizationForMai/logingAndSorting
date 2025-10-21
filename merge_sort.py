import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="merge_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def merge_sort_generator(arr):
    arr = list(arr)
    states = [arr.copy()] 
    def merge_sort_rec(a, start, end):
        if end - start <= 1:
            return a[start:end]
        mid = (start + end) // 2
        left = merge_sort_rec(a, start, mid)
        right = merge_sort_rec(a, mid, end)

        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
            temp = a.copy()
            temp[start : start + len(merged) + len(left) - i + len(right) - j] = (
                merged + left[i:] + right[j:]
            )
            states.append(temp.copy())

        merged.extend(left[i:])
        merged.extend(right[j:])
        a[start:end] = merged
        return merged

    merge_sort_rec(arr, 0, len(arr))

    for state in states:
        yield state
    yield "finish" 

nums = [random.randint(1, 50) for _ in range(15)]
logging.info(f"Исходный массив: {nums}")
timeStarting = time.time()
visualize_sorting(merge_sort_generator, nums, title="Merge Sort")
timeFinish = time.time()
logging.info(f'Время выполнение всего кода: {timeFinish - timeStarting}')