"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        movableptr = head
        copyhead = Node(head.val)
        copymovableptr = copyhead
        copymap = {}
        while movableptr:
            copymap[movableptr] = copymovableptr
            if movableptr.next:
                copynext = Node(movableptr.next.val)
                copymovableptr.next = copynext
            else:
                copynext = None
            copymovableptr = copynext
            movableptr = movableptr.next



        for key in copymap.keys():
            if key.random:
                randomnode = key.random
                copyrandom = copymap[randomnode]
                copymap[key].random = copyrandom

        return copyhead


        


        