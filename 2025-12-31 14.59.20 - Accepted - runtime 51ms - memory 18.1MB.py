class Solution:
    def minimumPartition(self, s: str, k: int) -> int:
        count = 0
        current = 0
        for digit in s:
            d = int(digit)
            if d > k:
                return -1
            new_val = current * 10 + d
            if new_val <= k:
                current = new_val
            else:
                count += 1
                current = d
        return count + 1