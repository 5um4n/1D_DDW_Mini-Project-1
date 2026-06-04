'''
import random


def gen_random_int(number: int, seed: int) -> list[int]:
    pass
    ### your code ###


def create_string(array: list[int]) -> str:
    pass
    ### your code ###

'''

def my_sort(array):
    
    def partition(lis, L, R):
        i, j = L, L 
        pivot = lis[R] 
        while j < R:
            if lis[j] < pivot:
                lis[i], lis[j] = lis[j], lis[i] 
                i += 1
            j += 1 
        lis[R], lis[i] = lis[i], lis[R] 
        return i

    def my_sort_helper(lis, L, R):
        if L < R:
            p = partition(lis, L, R) #
            my_sort_helper(lis, L, p-1) 
            my_sort_helper(lis, p+1, R)
            
    n = len(array)
    my_sort_helper(array, 0, n-1)

array = [0, 1, 2,4, 3, 7, 9, 11] 
my_sort(array)
print(array)
