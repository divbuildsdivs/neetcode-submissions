class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [0] * len(temperatures)
        for i in range(len(temperatures)-2, -1, -1):
            if temperatures[i] < temperatures[i+1]:
                stack[i] = 1
            else:
                j = i+1
                while temperatures[j] > temperatures[i] or stack[j] != 0:
                    # print(j, temperatures[j])
                    if temperatures[j] > temperatures[i]:
                        stack[i] = j - i
                        break
                    else:
                        j = j + stack[j]
            # print(stack)
        return stack
        