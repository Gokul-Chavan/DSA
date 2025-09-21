
arr = [2,5,3,6,9,-1]
n=len(arr)
k=2
k= k%n

print(arr[-k:]+arr[:-k])