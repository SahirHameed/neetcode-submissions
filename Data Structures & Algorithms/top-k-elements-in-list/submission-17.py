class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Need to get the frequency of each of the numbers
        # Return a list of size k of most frequent #'s in nums

        frequency = {}
        count = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            frequency[n] = 1 + frequency.get(n,0)
        
        for key, vals in frequency.items():
            count[vals].append(key)
        
        answer = []
        for i in range(len(count) - 1, 0, -1):
            for n in count[i]:
                answer.append(n)
                if len(answer) == k:
                    return answer
        return answer


        