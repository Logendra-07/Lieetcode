class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        minHeap = list(nums)
        heapq.heapify(minHeap)
        ans = []
        while minHeap:
            aliceNum = heapq.heappop(minHeap)
            if not minHeap:
                ans.append(aliceNum)
                break
            bobNum = heapq.heappop(minHeap)
            ans.append(bobNum)
            ans.append(aliceNum)
        return ans