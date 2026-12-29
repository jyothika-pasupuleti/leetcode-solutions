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
        curr = head

        while curr != None:
            if curr.child != None:
                next_node = curr.next
                child_head = self.flatten(curr.child)

                curr.next = child_head
                child_head.prev = curr
                curr.child = None
                
                while curr.next != None:
                    curr = curr.next

                if next_node != None:
                    curr.next = next_node
                    next_node.prev = curr

            curr = curr.next
        
        return head


   
        # res = []
        # def flat(curr):
        #     while curr != None:
        #         res.append(curr)

        #         if curr.child != None:
        #             flat(curr.child)

        #         curr = curr.next

        # flat(head)

        # for i in range(len(res)):
        #     res[i].child = None

        #     if i == 0:
        #         res[i].prev = None
        #     else:
        #         res[i].prev = res[i-1]

        #     if i == len(res)-1:
        #         res[i].next = None
        #     else:
        #         res[i].next = res[i+1]
        # return head



        