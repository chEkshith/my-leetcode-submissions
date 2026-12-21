class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        
        def backtrack(start, current, remaining):
            # Base case: target reach ayyam
            if remaining == 0:
                res.append(current.copy())
                return
            # Target cross chesam
            if remaining < 0:
                return
            
            for i in range(start, len(candidates)):
                # Choose
                current.append(candidates[i])
                # Same i ni malli pampistham, endukante same number reuse cheyochu
                backtrack(i, current, remaining - candidates[i])
                # Backtrack / Remove
                current.pop()
        
        backtrack(0, [], target)
        return res
