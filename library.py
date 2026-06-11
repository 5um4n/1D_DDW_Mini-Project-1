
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


#helper function 1: used only for comparisons
#----ranks by priority in this order : demographic, category, subcategory, name of clothing------
def comes_before(a, b): #takes 2 dictionaries as parameters to compare
    
    #convert all text to lowercase first

    if a["demographic"].lower() != b["demographic"].lower(): #checks the starting letter of each demographic
        return a["demographic"].lower() < b["demographic"].lower() # return True if in alphabetical order

    if a["category"].lower() != b["category"].lower():
        return a["category"].lower() < b["category"].lower()

    if a["subcategory"].lower() != b["subcategory"].lower():
        return a["subcategory"].lower() < b["subcategory"].lower()

    return a["name"].lower() < b["name"].lower()
#--------------------------------------------------------------------------------------------------


#------------new main sorting algorithm used-------------------------------------------------------------

def bucket_sort(arr):
    if len(arr) <= 1:
        return arr #returns back the array if empty array or only 1 item since sorting can't occur

    buckets = [[] for _ in range(26)] #creates 26 buckets for 'a' to 'z'

    # distributes items into buckets
    for item in arr:
        first_char = item["demographic"].lower()[0] #checks first letter
        index = ord(first_char) - ord("a") #coverts letter to number
        buckets[index].append(item) #places the item in the correct bucket

    
    #sort each bucket using insertion sort
    for bucket in buckets: #each bucket is a small list of items with same starting demographic letter
        for i in range(1, len(bucket)): 
            current = bucket[i]
            j = i - 1
            while j >= 0 and comes_before(current, bucket[j]): # checks if current item comes before the previous item then shift
                bucket[j + 1] = bucket[j]
                j -= 1
            bucket[j + 1] = current

    
    # Combines all sorted buckets into 1 sorted result list, preserving bucket order
    result = []
    for bucket in buckets:
        result.extend(bucket)

    return result

#-------------------------------------------------------------------------------------------------------------


#----------------helper function 2 used for classification of input data-------------------------------------
def classify_item(name):
    text = name.lower().strip()

    demographic = "Unisex" #assigns default category initially
    category = "Others"
    subcategory = "Others"

    # checks for key words in input that indicates women's clothing
    if "dress" in text:
        demographic, category, subcategory = "Women", "Dresses", "Dresses"
    elif "blouse" in text or "top" in text:
        demographic, category, subcategory = "Women", "Tops", "Blouses"
    elif "skirt" in text or "pants" in text:
        demographic, category = "Women", "Bottoms"
        subcategory = "Skirts" if "skirt" in text else "Pants"
    elif "earring" in text or "necklace" in text or "jewelry" in text:
        demographic, category, subcategory = "Women", "Accessories", "Jewelry"

    ## checks for key words in input that indicates men's clothing
    elif any(k in text for k in ["crewneck", "v-neck", "henley", "polo", "button down", "linen shirt"]):
        demographic, category, subcategory = "Men", "Tops", "Shirts"
    elif any(k in text for k in ["trousers", "sweatpants", "chinos"]):
        demographic, category = "Men", "Bottoms"
        if "trousers" in text:
            subcategory = "Trousers"
        elif "sweatpants" in text:
            subcategory = "Sweatpants"
        else:
            subcategory = "Chinos"

    ### checks for key words in input that indicates unisex clothing
    elif "jacket" in text or "sweatshirt" in text:
        demographic, category = "Unisex", "Outerwear"
        subcategory = "Jackets" if "jacket" in text else "Sweatshirts"
    elif "sunglasses" in text or "hat" in text or "cap" in text:
        demographic, category = "Unisex", "Accessories"
        subcategory = "Sunglasses" if "sunglasses" in text else "Headwear"
    elif "sneaker" in text or "running shoe" in text or "sandal" in text:
        demographic, category = "Unisex", "Shoes"
        if "sneaker" in text:
            subcategory = "Sneakers"
        elif "running shoe" in text:
            subcategory = "Running Shoes"
        else:
            subcategory = "Sandals"

    return demographic, category, subcategory
#----------------------------------------------------------------------------------------------------------