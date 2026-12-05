class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        
        # open_pars = ['(', '{', '[']

        closed_to_open = {
            ']': '[',
            ')': '(',
            '}': '{',
        }


        for char_s in s:
            if char_s not in closed_to_open:
                stk.append(char_s)
            else:
                # most recent open can be closed
                if stk:
                    if closed_to_open[char_s] == stk[-1]:
                        stk.pop()
                    else:
                        return False
                else:
                    return False
        
        if not stk:
            return True
        else:
            return False