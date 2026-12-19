class Solution:
    def jump(self, nums: List[int]) -> int:
        count,right,left,far = 0,0,0,0
        while right < len(nums) -1:
            for i in range(left ,right+1):
                far = max(far , nums[i] + i)
            left = right + 1
            right = far
            count +=1
        return count
