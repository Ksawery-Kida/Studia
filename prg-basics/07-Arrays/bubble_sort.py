def bubbleSort(arr):
    n = len(arr) # definiujemy n
    for i in range(n): #itrerujemy po wszystkich elementach
        for j in range(0, n-i-1): 
            if arr[j] > arr[j+1]: # Jeżeli element jest większy od następnego, zamieniamy je miejscami
                arr[j], arr[j+1] = arr[j+1], arr[j] 
    return arr #zwracamy wynik

if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    sorted_arr = bubbleSort(arr)
    print("Sorted array is:", sorted_arr)