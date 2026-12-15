# Problem statement
# A trainer has sorted assessment scores. Return a pair of scores whose sum equals the target. If
# no pair exists, return None.
# Input: scores = [20, 30, 40, 50, 60, 70, 80]; target = 90
# # Expected output: (20, 70)

def find(score, target):
    n = len(score)
    l , r = 0 , n - 1
    
    while l < r:
        total = score[l] + score[r]
        if total == target:
            return score[l], score[r]
        elif total < target:
            l += 1
        else: r -= 1
        
    return None    
        

score = [20, 30, 40, 50, 60, 70, 80]
target = 90
print(find(score, target))