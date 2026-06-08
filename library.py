
import random


def gen_random_int(number: int, seed: int) -> list[int]:
    result = list(range(number))
    
    ###
    random.seed(seed)
    random.shuffle(result)
    ###
    
    return result



def create_string(array: list[int]) -> str:
    
    return ", ".join(str(num) for num in array) + '.' #converts the sorted list of int into a comma-separated string




def my_sort(array): #used bubble sort version 1 
    
    n = len(array)

    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    
    return array 



def bucket_sort(arr):
    # handle small input
    if len(arr) <= 1:
        return arr

    # find min and max manually
    min_val = arr[0]
    max_val = arr[0]

    for num in arr:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num

    # if all same
    if min_val == max_val:
        return arr

    bucket_count = len(arr)
    buckets = [[] for _ in range(bucket_count)]

    # scatter into buckets
    val_range = max_val - min_val

    for num in arr:
        index = int((num - min_val) / val_range * (bucket_count - 1))
        buckets[index].append(num)

    # gather using MANUAL ORDERING
    result = []

    for bucket in buckets:
        for num in bucket:

            # insert into result in correct position
            inserted = False

            for i in range(len(result)):
                if num < result[i]:
                    result.insert(i, num)
                    inserted = True
                    break

            if not inserted:
                result.append(num)

    return result