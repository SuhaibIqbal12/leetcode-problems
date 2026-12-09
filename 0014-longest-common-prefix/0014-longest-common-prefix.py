class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        # Sort the words alphabetically
        strs.sort()

        # Store the first word
        first = strs[0]

        # Store the last word
        last = strs[-1]

        # Find the length of the shorter word
        length = min(len(first), len(last))

        # Compare characters one by one
        for i in range(length):

            # Check if characters are different
            if first[i] != last[i]:

                # Return characters before the mismatch
                return first[0:i]

        # If all compared characters match
        return first[0:length]