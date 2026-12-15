# Maximum rolling assessment average
# Find the highest average over three consecutive assessment scores.
# Problem statement
# A student completes seven assessments. Find the maximum average marks across any k
# consecutive assessments. The order cannot be changed.
# Input: marks = [60, 70, 80, 90, 50, 100, 85]; k = 3
# Expected output: 80.0

def max_avg(marks, k):
    n = len(marks)
    ans = -1
    
    for i in range(n - k + 1):
        avg = sum(marks[i: i + k]) // k
        ans = max(ans, avg)
    return ans

marks = [60, 70, 80, 90, 50, 100, 85]
k = 3

print("Maxi Avg : ", max_avg(marks, k))