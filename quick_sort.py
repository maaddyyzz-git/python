arrays = [15, 65, 45, 36, 25]


def partition(array_list, low, high):
    pivot = array_list[high]
    i = low - 1
    for j in range(low, high):
        if array_list[j] <= pivot:
            i += 1
            array_list[i], array_list[j] = array_list[j], array_list[i]
    array_list[i + 1], array_list[high] = array_list[high], array_list[i + 1]
    return i + 1


def quicksort(arrays_list, low=0, high=None):
    if high is None:
        high = len(arrays_list) - 1
    if low < high:
        pivot_index = partition(arrays_list, low, high)
        quicksort(arrays_list, low, pivot_index - 1)
        quicksort(arrays_list, pivot_index + 1, high)


quicksort(arrays)
print(arrays)