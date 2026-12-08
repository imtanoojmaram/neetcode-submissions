class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        # loop through the list
        # initiate k counter with 0 
        # traverse through list for each index see if its repeating
        # start with k = 0 index , if next number is diff skip 
        # if next number is same, keep going until number is different and when diff number appears swap that index i with index K+1 and then increment k
        k = 0
        for i in range(0, len(nums)-1) :
            if nums[i] == nums[i+1]:
                continue
            else:
                nums[k+1] = nums[i+1]
                k = k + 1
        return k+1
                