class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = l = count = 0
        target = threshold * k
        for r, value in enumerate(arr):
            count += arr[r]
            if r - l + 1 == k and count // k >= threshold:
                res += 1
                count -= arr[l]
                l += 1
            if r - l + 1 == k and count < target:
                count -= arr[l]
                l += 1
        return res 