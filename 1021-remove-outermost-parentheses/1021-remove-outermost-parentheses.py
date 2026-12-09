class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        

        # Store the final answer
        result = ""

        # Track the nesting depth
        count = 0

        # Traverse each character
        for ch in s:

            # If opening parenthesis
            if ch == "(":

                count += 1

                # Skip the outermost opening bracket
                if count > 1:
                    result += ch

            # If closing parenthesis
            else:

                count -= 1

                # Skip the outermost closing bracket
                if count > 0:
                    result += ch

        # Return the final answer
        return result