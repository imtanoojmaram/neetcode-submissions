class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

                # solution 3 : sort in the beginning itself + 2 pointers + "x+y = -z" => this is literally 2 sum + sorted + target but using 2 loops - why 2 loops ? the target in the array itself.

        nums.sort()

        # inner loop for calculating 2 sum
        # outer loop will be our target

        # [-4,-1,-1,0,1,2]

        triplets = []
        target = 0
        

        for i in range(0, len(nums)):
            # 2 pointer should reset after every iteration
            start = i + 1; end = len(nums) - 1

            # skip duplicates for outer loop
            if nums[i] == nums[i -1] and i > 0:
                continue

            while (start < end):
                s = nums[start] + nums[end] + nums[i]
                if s == target:
                    # if triplet not in triplets: takes O(N) for each check
                    #     triplets.append(triplet)
                    triplets.append([nums[i], nums[start], nums[end]])
                    start += 1
                    end -= 1

                    # skip duplicates for inner loop
                    while start < end and nums[start] == nums[i-1]:
                        start += 1
                    while start < end and nums[end] == nums[end + 1]:
                        end -= 1

                elif s < target:
                    start += 1
                else:
                    end -= 1

        return triplets
        