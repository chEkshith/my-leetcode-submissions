class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []
        
        def backtrack(current: str, open_count: int, close_count: int):
            # Base case: if length is 2*n, we have a valid combination
            if len(current) == 2 * n:
                result.append(current)
                return
            
            # We can add '(' if open < n
            if open_count < n:
                backtrack(current + "(", open_count + 1, close_count)
            
            # We can add ')' only if close < open
            if close_count < open_count:
                backtrack(current + ")", open_count, close_count + 1)
        
        backtrack("", 0, 0)
        return result