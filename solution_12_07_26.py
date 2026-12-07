class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        if n == 1:
            if hamsters[0] == '.':
                return 0
            else:
                return -1
        lastPlaced = -2
        num_food = 0

        for i in range(n-1):
            if hamsters[i] == '.' or lastPlaced == i-1:
                continue
            if (
                (i == 0 and hamsters[i+1] == 'H')
                or (i == n-1 and hamsters[i-1] == 'H')
                or (hamsters[i-1] == 'H' and hamsters[i+1] == 'H')
            ):
                return -1

            if hamsters[i+1] == '.':
                lastPlaced = i+1
            else:
                lastPlaced = i-1
            num_food += 1

        if hamsters[n-1] == 'H':
            if lastPlaced != n-2:
                if hamsters[n-2] == 'H':
                    return -1
                num_food += 1

        return num_food
