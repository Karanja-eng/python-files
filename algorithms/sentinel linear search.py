def sentinelSearch(arr, n, key):

    #last elememt of the array
    last = arr[n - 1]

    #element to be searched is placed at the last index 
    arr[n - 1] = key
    i = 0

    while (arr[i] != key):
        i += 1

    #put the last element back
    arr[n - 1]= last 

    if ((i < n -1) or (arr[n - 1] == key)):
        print(key, 'is present at index', i)
    else:
        print('Eement is not found ')

arr = [ 10, 20, 180, 30, 60, 110, 70]
n = len(arr)
key = 180

sentinelSearch(arr, n, key)