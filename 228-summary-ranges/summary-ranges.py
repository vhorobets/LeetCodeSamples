class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        n = len(nums)
        
        if n == 0:
            return []

        intervals = []

        b, e = nums[0], 0

        i = 1
        while i < n:
            if nums[i - 1] + 1 != nums[i]:
               intervals.append([b, nums[i - 1]])
               b = nums[i]
            i += 1

        if b == nums[n - 1]:
            intervals.append([b, b])
        else:
            intervals.append([b, nums[n - 1]])

        return self.transformArray(intervals)

        
    def transformArray(self, intervals):
        result = []

        for i in range(len(intervals)):
            s = str(intervals[i][0])

            if intervals[i][0] != intervals[i][1]:
                s += "->" + str(intervals[i][1])

            result.append(s)

        return result
    
