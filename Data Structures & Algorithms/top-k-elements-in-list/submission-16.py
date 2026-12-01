class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        count = [[] for _ in range(len(nums) + 1)]
        
        for n in nums:
          frequency[n] = 1 + frequency.get(n,0)
        
        for key, value in frequency.items():
          count[value].append(key)
        
        answer = []
        for num in range(len(count) - 1, 0, -1):
          for n in count[num]:
            answer.append(n)
            if len(answer) == k:
              return answer