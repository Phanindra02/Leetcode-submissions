class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        if n < 3:
            return []

        nums.sort()
        res = []

        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            target = -nums[i]
            l, h = i + 1, n - 1

            while l < h:
                s = nums[l] + nums[h]
                if s == target:
                    res.append([nums[i], nums[l], nums[h]])
                    l += 1
                    h -= 1
                    while l < h and nums[l] == nums[l - 1]:
                        l += 1
                    while l < h and nums[h] == nums[h + 1]:
                        h -= 1
                elif s < target:
                    l += 1
                else:
                    h -= 1

        return res