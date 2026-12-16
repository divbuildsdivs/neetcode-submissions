class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trust_map ={} 
        for x,y in trust:
            if x not in trust_map:
                trust_map[x] =set()
            trust_map[x].add(y)
        print(trust_map)
        count = 0
        for i in range(1, n+1):
            if i not in trust_map:
                for j in range(1, n+1):

                    if i != j:
                        # print('j', j, 'i', i, j not in trust_map , trust_map[j])
                        if j not in trust_map or i not in trust_map[j]:
                            return -1
                        else:
                            count += 1

                break
        # print(count)
        return i if count == n-1 else -1      