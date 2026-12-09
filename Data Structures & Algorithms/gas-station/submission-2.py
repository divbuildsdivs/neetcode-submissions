class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        totalGas = 0
        startIndex = 0
        N = len(gas)
        i = 0
        while startIndex > -1:
            totalGas = totalGas + gas[i] - cost[i]
            i = (i+1) % N
            if totalGas >= 0:
                if i == startIndex:
                    break
            else:
                if i <= startIndex:
                    startIndex = -1
                else:
                    startIndex = i
                    i = startIndex
                    totalGas = 0
        return startIndex 











        # while circuitIncomplete == True :
        #     totalGas += gas[currentStation]
        #     nextStation = (currentStation + 1) % N
        #     print("startIndex", startIndex, "totalGas", totalGas, "nextStation", nextStation, "cost", cost[nextStation])
        #     if nextStation == startIndex and cost[nextStation] <= totalGas:
        #         circuitIncomplete = False
        #         startIndex += 1
        #     elif cost[nextStation] <= totalGas:
        #         totalGas -= cost[nextStation]      
        #     else:
        #         totalGas = 0
        #         startIndex = nextStation
        #         if startIndex == 0:
        #             startIndex = -1
        #             circuitIncomplete = False
        #     currentStation = nextStation
        # return startIndex
            
