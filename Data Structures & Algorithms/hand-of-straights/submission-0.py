class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hmap = {}
        if len(hand) % groupSize != 0:
            return False
        for num in hand:
            if num not in hmap:
                hmap[num] = 0
            hmap[num] += 1
        key_heap= list(hmap.keys())
        heapq.heapify(key_heap)
        sizeCount = 0
        num = key_heap[0]
        while len(key_heap):
            if sizeCount == 0:
                num = key_heap[0]
                if hmap[num] == 1:
                    heapq.heappop(key_heap)
                hmap[num] -= 1
            else:
                num += 1
                if num in hmap and hmap[num] > 0:  
                    if hmap[num] == 1:
                        if key_heap[0] == num:
                            heapq.heappop(key_heap)
                        else:
                            return False
                    hmap[num] -= 1
                else:
                    return False
            sizeCount = (sizeCount + 1) % groupSize
        return True



        

        
        