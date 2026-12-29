class MedianFinder:

    def __init__(self):
        self.small, self.large = [], []
        

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -1 * num)

        #balance the heaps
        if len(self.large) > len(self.small) + 1:
            val = -1 * heapq.heappop(self.large)
            heapq.heappush(self.small, val)

        elif len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        
    def findMedian(self) -> float:
        if len(self.large) > len(self.small):
            return float(self.large[0])

        elif len(self.large) < len(self.small):
            return float(-1 * self.small[0])

        return (-1 * self.small[0] + self.large[0]) / 2.0
        
        