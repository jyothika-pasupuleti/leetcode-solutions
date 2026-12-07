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

        # if head == None:
        #     return None
        # curr = head

        # d = {}

        # while curr != None:
        #     d[curr] = Node(curr.val)
        #     curr = curr.next

        # curr = head

        # while curr != None:
        #     if curr.next == None:
        #         d[curr].next = None
        #     else:
        #         d[curr].next = d[curr.next]

        #     if curr.random == None:
        #         d[curr].random = None
        #     else:
        #         d[curr].random = d[curr.random]

        #     curr = curr.next
        

        # return d[head]

        curr = head

        while curr != None:
            temp = Node(curr.val)
            temp.next = curr.next
            curr.next = temp
            curr = curr.next.next

        curr = head

        while curr != None:
            if curr.random == None:
                curr.next.random = None
            else:
                curr.next.random = curr.random.next

            curr = curr.next.next

        curr = head
        dummy = Node(-1)
        res = dummy

        while curr != None:
            res.next = curr.next
            res = res.next
            next_node = curr.next.next

            curr.next = next_node
            curr = curr.next

        return dummy.next
            



        