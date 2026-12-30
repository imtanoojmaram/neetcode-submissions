class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # input type : array ; objective : top k most frequent elements
        # brute force : counting the occurence of each number in nested loops
        # we already worked on similar structure : membership and frequency

        count = {}
        # if same number present in all locations then we need our max index to be equal to length of nums
        freq = [[] for i in range(len(nums)+1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        for element, frequency in count.items():
            freq[frequency].append(element)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res

        
    # learnings
    # 1. Bucket sorting - using indicies as buckets for counting based sorting. We can use this idea by creating a list where the index represents a frequency, and at each index we store all numbers that appear exactly that many times.
    # 2. initialization of freq is everything here . rest everything is basic

