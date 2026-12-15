class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hestset = set()

        for n in nums:
            if n in hestset:
                return True
            hestset.add(n)
        return False