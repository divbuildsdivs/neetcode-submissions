class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        orderMap = {}
        for i in range(len(order)):
            orderMap[order[i]] = i
        
        N = len(words)
        
        for i in range(N - 1):
            w1, w2 = words[i], words[i+1]
            c = 0
            while c < len(w1) and c < len(w2):
                if w1[c] == w2[c]:
                    c += 1
                    if c == len(w2) and c < len(w1):
                        return False
                else:
                    if orderMap[w1[c]] < orderMap[w2[c]]:
                        c = len(w2)
                    else:
                        return False
            i += 1
        return True

        