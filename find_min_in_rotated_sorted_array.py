from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1
        res = nums[0]

        while left <= right:
            if nums[left] < nums[right]:
                res = min(nums[left], res)
                break

            mid = (left + right) // 2
            res = min(nums[mid], res)

            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid - 1

        return res


if __name__ == "__main__":
    s = Solution()

    print(s.findMin([8, 1, 2, 4, 5, 6, 7]))
