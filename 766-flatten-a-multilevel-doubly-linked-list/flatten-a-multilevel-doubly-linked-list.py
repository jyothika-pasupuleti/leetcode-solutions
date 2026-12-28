"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        res = []
        def flat(curr):
            while curr != None:
                res.append(curr)

                if curr.child != None:
                    flat(curr.child)

                curr = curr.next

        flat(head)


        for i in range(len(res)):
            res[i].child = None

            if i == 0:
                res[i].prev = None
            else:
                res[i].prev = res[i-1]

            if i == len(res)-1:
                res[i].next = None
            else:
                res[i].next = res[i+1]

        return head
