class Solution:
    def isValid(self, s: str) -> bool:
        match = {
            '(': ')',
            '{': '}',
            '[': ']'
        }
        stack = []
        for char in s:
            if char in match:
                stack.append(char)
            else:
                if stack and char == match[stack[-1]]:
                    stack.pop()
                else:
                    return False

        if stack == []:
            return True
        else:
            return False        