class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        # Different lengths cannot be isomorphic
        if len(s) != len(t):
            return False

        # Store mappings from s to t
        st = {}

        # Store mappings from t to s
        ts = {}

        # Traverse both strings together
        for i, j in zip(s, t):

            # Check whether i is already mapped
            if i in st:

                # Check whether the old mapping is different
                if st[i] != j:
                    return False

            else:
                # Store the new forward mapping
                st[i] = j

            # Check whether j is already mapped
            if j in ts:

                # Check whether the reverse mapping is different
                if ts[j] != i:
                    return False

            else:
                # Store the new reverse mapping
                ts[j] = i

        # All mappings are valid
        return True