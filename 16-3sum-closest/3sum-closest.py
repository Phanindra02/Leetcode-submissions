class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        closest = float("inf")

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, h = i + 1, len(nums) - 1
            while l < h:
                cur = nums[i] + nums[l] + nums[h]
                if cur == target:
                    return cur
                if abs(cur - target) < abs(closest - target):
                    closest = cur
                if cur > target:
                    h -= 1
                else:
                    l += 1

        return int(closest)