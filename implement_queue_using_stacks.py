"""
LeetCode 232 - Implement Queue using Stacks

Implement a first in first out (FIFO) queue using only two stacks.
The implemented queue should support all the functions of a normal queue
(push, peek, pop, and empty).

Approach:
- Use two stacks: stack_in (for push) and stack_out (for pop/peek).
- Push: Always push to stack_in. O(1)
- Pop/Peek: If stack_out is empty, transfer all elements from stack_in
  to stack_out (this reverses the order, giving FIFO behavior).
  Then pop/peek from stack_out.
- Amortized O(1) per operation since each element is moved at most twice.

Time Complexity: O(1) amortized for all operations
Space Complexity: O(n) where n is the number of elements in the queue
"""


class MyQueue(object):
    """
    Implements a queue using two stacks.

    :method push: Pushes element x to the back of the queue.
    :method pop: Removes the element from the front of the queue and returns it.
    :method peek: Returns the element at the front of the queue without removing it.
    :method empty: Returns True if the queue is empty, False otherwise.
    """

    def __init__(self):
        """
        Initialize the queue with two stacks.
        """
        self.stack_in = []   # stack for enqueue
        self.stack_out = []  # stack for dequeue

    def push(self, x):
        """
        Push element x to the back of the queue.

        :type x: int
        :rtype: None
        """
        self.stack_in.append(x)

    def pop(self):
        """
        Removes the element from the front of the queue and returns it.

        :rtype: int
        """
        self._move_to_out()
        return self.stack_out.pop()

    def peek(self):
        """
        Returns the element at the front of the queue.

        :rtype: int
        """
        self._move_to_out()
        return self.stack_out[-1]

    def empty(self):
        """
        Returns whether the queue is empty.

        :rtype: bool
        """
        return not self.stack_in and not self.stack_out

    def _move_to_out(self):
        """
        Transfers elements from stack_in to stack_out only when stack_out is empty.
        This reversal gives us FIFO ordering from two LIFO stacks.
        """
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())


if __name__ == "__main__":
    # Test case from LeetCode
    queue = MyQueue()

    queue.push(1)
    queue.push(2)
    print(queue.peek())   # Output: 1 (front of queue)
    print(queue.pop())    # Output: 1 (removes front)
    print(queue.empty())  # Output: False

    # Additional test
    queue.push(3)
    queue.push(4)
    print(queue.pop())    # Output: 2
    print(queue.pop())    # Output: 3
    print(queue.pop())    # Output: 4
    print(queue.empty())  # Output: True
