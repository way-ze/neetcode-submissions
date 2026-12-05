class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L = 0
        R = len(numbers) - 1

        while L < R:
            sum_nums = numbers[L] + numbers[R]
            if sum_nums < target:
                L += 1
            elif sum_nums > target:
                R -= 1
            else:
                return [L+1, R+1]
        