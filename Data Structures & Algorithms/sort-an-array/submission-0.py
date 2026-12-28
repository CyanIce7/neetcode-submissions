class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) < 2:
            return nums
        else:
            m = len(nums) // 2
            lst1 = self.sortArray(nums[0:m])
            lst2 = self.sortArray(nums[m:])
            merged = self._merge(lst1, lst2)
            return merged

        
    def _merge(self, lst1, lst2):
        res = []
        i, j = 0, 0
        while i < len(lst1) and j < len(lst2):
            if lst1[i] < lst2[j]:
                res.append(lst1[i])
                i += 1
            else:
                res.append(lst2[j])
                j += 1
        if i < len(lst1):
            res.extend(lst1[i::])
        if j < len(lst2):
            res.extend(lst2[j::])
        return res