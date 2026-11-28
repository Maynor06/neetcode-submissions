class Solution:
    def isValid(self, s: str) -> bool:
        simbolo = {"(": ")", "[": "]", "{": "}" }
        stack = []

        for c in s:
            if c in simbolo:
                stack.append(c)
            elif len(stack) > 0:
                if simbolo[stack[-1]] == c:
                    stack.pop()
                else:
                    return False
            else:
                return False
        
        return len(stack) == 0