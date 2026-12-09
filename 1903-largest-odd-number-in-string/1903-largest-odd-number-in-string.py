class Solution:
    def largestOddNumber(self, num: str) -> str:

        # Traverse the string from right to left
        for i in range(len(num) - 1, -1, -1):

            # Convert the digit into an integer and check if it is odd
            if int(num[i]) % 2 != 0:

                # Return the substring including the odd digit
                return num[0:i+1]

        # Return an empty string if no odd digit exists
        return ""