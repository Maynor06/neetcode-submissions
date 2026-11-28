class Solution:
    def isValid(self, s: str) -> bool:
        simbolos = {"(": ")", "{": "}", "[": "]"}
        stack = []
        for c in s:
            if c in simbolos:
                stack.append(c)
            elif len(stack) > 0:
                if simbolos[stack[-1]] == c:
                    stack.pop()
                else:
                    return False
            else:
                return False
        
        return len(stack) == 0
