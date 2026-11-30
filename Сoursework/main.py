from Timsort import timsort
from Selection_sort import selectionsort
import time
from random import shuffle

def sortcheck(l):
    for i in range(1, len(l)):
        if l[i-1] > l[i]:
            return False
    return True

TESTS = 100
size = 12

print("random array:")
while size < 15000:
    l1 = [i for i in range(size)]
    l2 = l1
    timtime = 0
    selectiontime = 0
    for i in range(TESTS):
        shuffle(l1)
        l2 = l1
        timsort_start = time.perf_counter()
        l1 = timsort(l1)
        timsort_end = time.perf_counter()
        timtime += timsort_end - timsort_start

        selectionsort_start = time.perf_counter()
        l2 = selectionsort(l2)
        selectionsort_end = time.perf_counter()
        selectiontime += selectionsort_end - selectionsort_start


    print(f'size = {size}, timsort - {timtime/TESTS} sec., selection sort - {selectiontime/TESTS} sec.')
    if not sortcheck(l1) or not sortcheck(l2):
        print("ERROR")
        break
    size*=2

print("increasing array:")
size = 12
while size < 15000:
    l1 = [i for i in range(size)]
    l2 = l1
    timtime = 0
    selectiontime = 0
    for i in range(TESTS):
        l2 = l1
        timsort_start = time.perf_counter()
        l1 = timsort(l1)
        timsort_end = time.perf_counter()
        timtime += timsort_end - timsort_start

        selectionsort_start = time.perf_counter()
        l2 = selectionsort(l2)
        selectionsort_end = time.perf_counter()
        selectiontime += selectionsort_end - selectionsort_start


    print(f'size = {size}, timsort - {timtime/TESTS} sec., selection sort - {selectiontime/TESTS} sec.')
    if not sortcheck(l1) or not sortcheck(l2):
        print("ERROR")
        break
    size*=2

print("decreasing array:")
size = 12
while size < 15000:
    l1 = [i for i in range(size, 0, -1)]
    l2 = l1
    timtime = 0
    selectiontime = 0
    for i in range(TESTS):
        l2 = l1
        timsort_start = time.perf_counter()
        l1 = timsort(l1)
        timsort_end = time.perf_counter()
        timtime += timsort_end - timsort_start

        selectionsort_start = time.perf_counter()
        l2 = selectionsort(l2)
        selectionsort_end = time.perf_counter()
        selectiontime += selectionsort_end - selectionsort_start


    print(f'size = {size}, timsort - {timtime/TESTS} sec., selection sort - {selectiontime/TESTS} sec.')
    if not sortcheck(l1) or not sortcheck(l2):
        print("ERROR")
        break
    size*=2