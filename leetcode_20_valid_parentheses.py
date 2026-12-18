class Solution:
    def isValid(self, s: str) -> bool:
        # Map closing brackets to their corresponding opening brackets
        bracket_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        stack = []

        for char in s:
            # If it's an opening bracket, push to stack
            if char not in bracket_map:
                stack.append(char)
            # If it's a closing bracket
            else:
                # Check if stack is empty or the top doesn't match
                if not stack or stack.pop() != bracket_map[char]:
                    return False

        # If stack is empty, all brackets were matched
        return len(stack) == 0
