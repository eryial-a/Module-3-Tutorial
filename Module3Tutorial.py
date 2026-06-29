#---------------------------OOP Programing---------------------------
class Solution:
    # first solution: bubble sort, works but takes too much time
    def sort011(arr):
        n = len(arr)

        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]: 
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]

    # expected solution by GfG
    def sort012(arr):
        n = len(arr)
    
        # initialize three pointers:
        # lo: boundary for 0s
        # mid: current element being checked
        # hi: boundary for 2s
        lo = 0
        hi = n - 1
        mid = 0

        # process elements until mid crosses hi
        while mid <= hi:
            if arr[mid] == 0:
                arr[lo], arr[mid] = arr[mid], arr[lo]
                lo += 1
                mid += 1
            elif arr[mid] == 1:
                mid += 1
            else:
                # current is 2: swap with hi and move hi backward
                # do not increment mid, as swapped value needs
                # to be re-checked
                arr[mid], arr[hi] = arr[hi], arr[mid]
                hi -= 1

#---------------------------Functional Programming---------------------------

class Solution:
    # first solution: iterate through list, works but doesnt take advantage of sorted list
    def tryOne(self, arr, k):
        n = len(arr)
        for i in range(n):
            if arr[i] == k:
                return i
            else:
                return -1
            
            
    # second solution: start in middle of array, move left or right as needed to find number
    def firstSearch(self, arr, k):
        lo = 0 # lower boundary
        hi = len(arr) - 1 # upper boundary
        a = -1 # index to return

        while lo <= hi: #while there are numbers between the boundaries
            mid = lo + (hi - lo) // 2 #starts in middle, lo increases to move to the right, hi decreases to move left

            if arr[mid] == k: # if found
                a = mid         # store index in answer
                hi = mid - 1    # move left in list to find earlier occurances
            elif arr[mid] < k:
                lo = mid + 1      # move right
            else:
                hi = mid - 1     # move left

        return a
            
            
        

