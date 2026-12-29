class Solution:
    def isValid(self, s: str) -> bool:
        matching = {
            '(' : ')',
            '{' : '}',
            '[' : ']'
        }

        stak = []

        for char in s:
            if char in matching:
                stak.append(char)
            else:
                if stak and char == matching[stak[-1]]:
                    stak.pop()
                else:
                    return False

        if stak == []:
            return True
        else:
            return False 
        