class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char in ("(", "{", "["):
                stack.append(char)
            else:
                if stack:
                    if char == ")":
                        if stack[-1] == "(":
                            stack.pop()
                        else:
                            return False
                    elif char == "}":
                        if stack[-1] == "{":
                            stack.pop()
                        else:
                            return False
                    elif char == "]":
                        if stack[-1] == "[":
                            stack.pop()
                        else:
                            return False
                else:
                    return False
        
        print(stack)

        if stack:
            return False

        return True