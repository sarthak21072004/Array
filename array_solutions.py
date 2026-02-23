# Question 1
def reverse_array(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr


# Question 2
def find_max_min(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if len(arr) == 0:
        raise ValueError("Array cannot be empty")

    maximum = arr[0]
    minimum = arr[0]

    for element in arr[1:]:
        if element > maximum:
            maximum = element
        if element < minimum:
            minimum = element

    return maximum, minimum


# Question 3
def find_sum(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    total = 0
    for element in arr:
        total += element

    return total


# Question 4
def second_largest(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if len(arr) < 2:
        raise ValueError("Array must contain at least two elements")

    largest = float('-inf')
    second = float('-inf')

    for element in arr:
        if element > largest:
            second = largest
            largest = element
        elif largest > element > second:
            second = element

    if second == float('-inf'):
        raise ValueError("No second largest element found")

    return second


# Question 5
def count_frequency(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    frequency = {}

    for element in arr:
        if element in frequency:
            frequency[element] += 1
        else:
            frequency[element] = 1

    return frequency


# Question 6
def is_sorted(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True


# Question 7
def rotate_right(arr, k):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    n = len(arr)
    if n == 0:
        return arr

    k = k % n

    arr.reverse()
    arr[:k] = reversed(arr[:k])
    arr[k:] = reversed(arr[k:])

    return arr


# Question 8
def find_pair(arr, target):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    seen = set()

    for element in arr:
        complement = target - element
        if complement in seen:
            return (complement, element)
        seen.add(element)

    return None


# Question 9
def remove_duplicates(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    seen = set()
    result = []

    for element in arr:
        if element not in seen:
            result.append(element)
            seen.add(element)

    return result


# Question 10
def merge_sorted(arr1, arr2):
    if not isinstance(arr1, list) or not isinstance(arr2, list):
        raise TypeError("Both inputs must be lists")

    i = 0
    j = 0
    merged = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1

    while i < len(arr1):
        merged.append(arr1[i])
        i += 1

    while j < len(arr2):
        merged.append(arr2[j])
        j += 1

    return merged


# Question 11
def remove_element(arr, value):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    result = []
    for element in arr:
        if element != value:
            result.append(element)

    return result


# Question 12
def find_missing(arr, n):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if n <= 0:
        raise ValueError("n must be positive")

    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)

    return expected_sum - actual_sum


# Question 13
def find_duplicates(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    seen = set()
    duplicates = set()

    for element in arr:
        if element in seen:
            duplicates.add(element)
        else:
            seen.add(element)

    return list(duplicates)


# Question 14
def intersection(arr1, arr2):
    if not isinstance(arr1, list) or not isinstance(arr2, list):
        raise TypeError("Both inputs must be lists")

    return list(set(arr1) & set(arr2))


# Question 15
def union(arr1, arr2):
    if not isinstance(arr1, list) or not isinstance(arr2, list):
        raise TypeError("Both inputs must be lists")

    return list(set(arr1) | set(arr2))


# Question 16
def arrays_equal(arr1, arr2):
    if not isinstance(arr1, list) or not isinstance(arr2, list):
        raise TypeError("Both inputs must be lists")

    return sorted(arr1) == sorted(arr2)


# Question 17
def find_leaders(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    leaders = []
    max_from_right = float('-inf')

    for element in reversed(arr):
        if element > max_from_right:
            leaders.append(element)
            max_from_right = element

    leaders.reverse()
    return leaders


# Question 18
def move_zeroes(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    result = []
    zero_count = 0

    for element in arr:
        if element == 0:
            zero_count += 1
        else:
            result.append(element)

    return result + [0] * zero_count


# Question 19
def subarray_sum(arr, target):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    start = 0
    current_sum = 0

    for end in range(len(arr)):
        current_sum += arr[end]

        while current_sum > target and start <= end:
            current_sum -= arr[start]
            start += 1

        if current_sum == target:
            return (start, end)

    return None


# Question 20
def rotate_left(arr, k):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    n = len(arr)
    if n == 0:
        return arr

    k = k % n

    arr.reverse()
    arr[:n - k] = reversed(arr[:n - k])
    arr[n - k:] = reversed(arr[n - k:])

    return arr


# Question 21
def kth_smallest(arr, k):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if k <= 0 or k > len(arr):
        raise ValueError("k is out of range")

    return sorted(arr)[k - 1]


# Question 22
def all_subarrays(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    result = []
    for start in range(len(arr)):
        for end in range(start, len(arr)):
            result.append(arr[start:end + 1])

    return result


# Question 23
def max_subarray_sum(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if len(arr) == 0:
        raise ValueError("Array cannot be empty")

    max_sum = arr[0]
    current_sum = arr[0]

    for element in arr[1:]:
        current_sum = max(element, current_sum + element)
        max_sum = max(max_sum, current_sum)

    return max_sum


# Question 24
def rearrange_alternate(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    sorted_arr = sorted(arr)
    result = []

    left = 0
    right = len(sorted_arr) - 1

    while left <= right:
        if left != right:
            result.append(sorted_arr[right])
            result.append(sorted_arr[left])
        else:
            result.append(sorted_arr[left])
        left += 1
        right -= 1

    return result


# Question 25
def majority_element(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    count = 0
    candidate = None

    for element in arr:
        if count == 0:
            candidate = element
        count += 1 if element == candidate else -1

    if arr.count(candidate) > len(arr) // 2:
        return candidate

    return None


# Question 28
def sort_012(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        elif arr[mid] == 2:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
        else:
            raise ValueError("Array must contain only 0, 1, and 2")

    return arr


# Question 29
def longest_consecutive(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if len(arr) == 0:
        return 0

    numbers = set(arr)
    longest = 0

    for element in numbers:
        if element - 1 not in numbers:
            current = element
            streak = 1

            while current + 1 in numbers:
                current += 1
                streak += 1

            longest = max(longest, streak)

    return longest


# Question 32
def max_product_pair(arr):
    if not isinstance(arr, list):
        raise TypeError("Input must be a list")

    if len(arr) < 2:
        raise ValueError("Array must contain at least two elements")

    arr_sorted = sorted(arr)
    return max(
        arr_sorted[0] * arr_sorted[1],
        arr_sorted[-1] * arr_sorted[-2]
    )
