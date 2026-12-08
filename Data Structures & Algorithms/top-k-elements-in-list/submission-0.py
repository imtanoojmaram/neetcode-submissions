class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # create a hash_map with n
        freq_Map = {}
        freq_list = [[] for  i in range(len(nums) + 1)]

        for num in nums:
            freq_Map[num] = freq_Map.get(num, 0) + 1
        for num, cnt in freq_Map.items():
            freq_list[cnt].append(num)

        res = []
        for i in range(len(freq_list) - 1, 0, -1):
            for num in freq_list[i]:
                res.append(num)
                if len(res) == k:
                    return res
