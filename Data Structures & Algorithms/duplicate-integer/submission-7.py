class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # input shape : array
        # input properties : nature of req : membership & frequency -> potential patterns : hash set, frequency map, bitset ; array is sorted -> doesnot matter here
        # brute force : comparing every element to every other element
        # size constraint : max size is 10^5 -> acceptable complexity would be O(n)
        # value constraints : -10^9 <= nums[i] <= 10^9 saying hashmap
        # the ask : "duplicates"
        
        hash_set = set()

        for i in nums:
            if i not in hash_set:
                hash_set.add(i)
            else:
                return True
        return False

        # takeaways/learnings:
        # 1. hashset(python set) and hashmap(python dict) are different 
        # 2. hashset uses hashmap under the hood
        # 3. This can be a fundamental block for further complex algo's down the line

