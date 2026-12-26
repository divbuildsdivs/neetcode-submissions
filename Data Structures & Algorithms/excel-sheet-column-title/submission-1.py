class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = ""
        alpha = ['0', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L','M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        while columnNumber > 0:
            columnNumber -= 1
            alphanum = columnNumber % 26
            res += alpha[alphanum + 1]
            columnNumber = columnNumber // 26
        
        return res[::-1]
        

            
        