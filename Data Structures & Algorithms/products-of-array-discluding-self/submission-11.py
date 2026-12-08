class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        op_lst = []

        for i in range(len(nums)):
            # print(i)
            num_lst = list(tuple(nums))
            num_lst.pop(i)
            # print(num_lst)
            res = 1
            for num in num_lst:
                res *= num
            op_lst.append(res)
        return op_lst
