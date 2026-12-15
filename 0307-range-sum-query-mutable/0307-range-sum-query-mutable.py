class NumArray:

    def __init__(self, nums):
        self.n = len(nums)
        self.nums = nums[:]
        self.tree = [0] * (self.n + 1)

        for i in range(self.n):
            self._add(i + 1, nums[i])

    def _add(self, index, value):
        while index <= self.n:
            self.tree[index] += value
            index += index & -index

    def update(self, index, val):
        difference = val - self.nums[index]
        self.nums[index] = val
        self._add(index + 1, difference)

    def _prefix_sum(self, index):
        total = 0

        while index > 0:
            total += self.tree[index]
            index -= index & -index

        return total

    def sumRange(self, left, right):
        return self._prefix_sum(right + 1) - self._prefix_sum(left)