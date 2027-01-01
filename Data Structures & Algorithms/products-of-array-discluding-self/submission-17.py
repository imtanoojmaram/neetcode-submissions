class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        res = [0] * len(nums)
        prefix_arr = [0] * len(nums)
        sfx_arr = [0] * len(nums)

        prefix_arr[0] = sfx_arr[n-1] = 1

        pdt = s_pdt = 1
        for i in range(1, len(nums)):
            pdt *= nums[i - 1]
            prefix_arr[i] = pdt

        for i in range(len(nums) - 2, -1, -1):
            s_pdt *= nums[i + 1]
            sfx_arr[i] = s_pdt
        
        for i in range(len(nums)):
            res[i] = prefix_arr[i] * sfx_arr[i]

        return res

        # learnings
        # 1. divide the problem into different small problems. First calculate the cumulative product of all numbers. Second, store the cum pdt at given index. Third, store the prev cum pdt at current index  
        # implementing the prefix (left to right) :
        # first cumlative pdt => pdt *= nums[i]
        # next i want to store this inside an array in its respective index 
        # cum pdt up until current index => cum_pdt_arr[i] = pdt
        # the sequencce is pdt *= nums[i] ; cum_pdt_arr[i] = pdt
        # if i dont want current index to be involved then u can chaange sequence cum_pdt_arr[i] = pdt ; pdt *= nums[i]

        # 2. the gap between the idea and the code:
        # Meaning: sfx[i] = product of everything after i, not including i.
        # Edges: sfx[n-1] = 1, so the loop runs from n-2 to 0.
        # Update: running value *= nums[i+1], then store it.
        # My mistake: I started at the edge and read past it. I also used two neighbors instead of a running product, and stopped before index 0.

        



