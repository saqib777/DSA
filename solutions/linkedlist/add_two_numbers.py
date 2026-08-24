# Algorithm: Elementary Math with Carry (Iterative)
# Time Complexity:  O(max(m, n)) — length of the longer list
# Space Complexity: O(max(m, n)) — result list length

class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next  = next


def add_two_numbers(l1: Node, l2: Node) -> Node:
    """
    Two linked lists represent integers stored in REVERSE order.
    Each node holds a single digit. Add the numbers and return
    the sum as a linked list (also in reverse order).

    Example:
        l1 = 2 → 4 → 3  (represents 342)
        l2 = 5 → 6 → 4  (represents 465)
        result = 7 → 0 → 8  (represents 807)

    Approach: simulate digit-by-digit addition with a carry.
    Process both lists simultaneously until both are exhausted
    and carry is zero.
    """
    dummy   = Node(0)
    current = dummy
    carry   = 0

    while l1 or l2 or carry:
        val1   = l1.value if l1 else 0
        val2   = l2.value if l2 else 0
        total  = val1 + val2 + carry
        carry  = total // 10
        digit  = total % 10

        current.next = Node(digit)
        current = current.next

        if l1: l1 = l1.next
        if l2: l2 = l2.next

    return dummy.next


def add_two_numbers_same_order(l1: Node, l2: Node) -> Node:
    """
    Variant: digits stored in FORWARD order (most significant first).
    Use a stack to reverse processing order.
    Time: O(m + n), Space: O(m + n)
    """
    def to_stack(node):
        stack = []
        while node:
            stack.append(node.value)
            node = node.next
        return stack

    s1, s2  = to_stack(l1), to_stack(l2)
    carry   = 0
    head    = None

    while s1 or s2 or carry:
        val1  = s1.pop() if s1 else 0
        val2  = s2.pop() if s2 else 0
        total = val1 + val2 + carry
        carry = total // 10
        node  = Node(total % 10)
        node.next = head
        head = node

    return head


def build(values: list) -> Node:
    if not values: return None
    head = Node(values[0]); cur = head
    for v in values[1:]: cur.next = Node(v); cur = cur.next
    return head

def to_list(node: Node) -> list:
    r = []
    while node: r.append(node.value); node = node.next
    return r


if __name__ == "__main__":
    l1 = build([2, 4, 3])
    l2 = build([5, 6, 4])
    print(to_list(add_two_numbers(l1, l2)))   # [7, 0, 8]

    l1 = build([9, 9, 9, 9, 9, 9, 9])
    l2 = build([9, 9, 9, 9])
    print(to_list(add_two_numbers(l1, l2)))   # [8,9,9,9,0,0,0,1]
