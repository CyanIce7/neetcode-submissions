class Solution:
    def topKFrequent(self, nums: List[int], k_freq: int) -> List[int]:
        hash_map = {}  # Number: Frequency
        for num in nums:
            if num not in hash_map:
                hash_map[num] = 1
            else:
                hash_map[num] += 1
        
        buckets = [[] for i in range(max(hash_map.values()))]
        for k, v in hash_map.items():
            buckets[v - 1].append(k)
        
        output = []
        output_len = 0
        index = -1
        while output_len < k_freq:
            if buckets[index] != []:
                output.extend(buckets[index])
                output_len += len(buckets[index])
            index -= 1
        return output

        
        