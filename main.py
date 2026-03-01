# Name: Vaibhav Kumar
# Roll No: 2501730427

import os
import re

# Stack ADT
class Stack:
    def __init__(self):
        self.arr = []

    def push(self, x):
        self.arr.append(x)

    def pop(self):
        if self.is_empty():
            return None
        return self.arr.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.arr[-1]

    def is_empty(self):
        return len(self.arr) == 0

    def size(self):
        return len(self.arr)


# Factorial
def fact(n):
    if n < 0:
        return "Invalid"
    if n == 0 or n == 1:
        return 1
    return n * fact(n - 1)


# Fibonacci

count_naive = 0
count_memo = 0

def fib(n):
    global count_naive
    count_naive += 1
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)


def fib_mem(n, dp=None):
    global count_memo

    if dp is None:
        dp = {}

    count_memo += 1

    if n in dp:
        return dp[n]

    if n <= 1:
        dp[n] = n
    else:
        dp[n] = fib_mem(n-1, dp) + fib_mem(n-2, dp)

    return dp[n]

# Binary Search

def binary_search(arr, key, l, r):
    if l > r:
        return -1

    mid = (l + r) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, l, mid-1)
    else:
        return binary_search(arr, key, mid+1, r)


# Tower of Hanoi
st = Stack()

def hanoi(n, s, h, d):
    if n == 1:
        st.push(f"Moving disk 1 from {s} to {d}")
        return

    hanoi(n-1, s, d, h)
    st.push(f"Moving disk {n} from {s} to {d}")
    hanoi(n-1, h, s, d)


# Main Function
def main():
    out = []

    # Fibonacci
    out.append("\nFibonacci:")
    for n in [5, 10, 20, 30]:
        global count_naive, count_memo
        count_naive = 0
        count_memo = 0

        a = fib(n)
        b = fib_mem(n)

        out.append(f"\nFib({n})")
        out.append(f"Naive: {a}, Calls: {count_naive}")
        out.append(f"Memo: {b}, Calls: {count_memo}")

    # Factorial
    out.append("Factorial:")
    for n in [0, 1, 5, 10]:
        out.append(f"fact({n}) = {fact(n)}")

    # Binary Search
    out.append("\nBinary Search:")
    arr = [1, 3, 5, 7, 9, 11, 13]
    for k in [7, 1, 13, 2]:
        out.append(f"Search {k} -> {binary_search(arr, k, 0, len(arr)-1)}")

    out.append(f"Search in empty array -> {binary_search([], 5, 0, -1)}")

    # Hanoi
    out.append("\nTower of Hanoi (n=3):")
    hanoi(3, 'A', 'B', 'C')
    while not st.is_empty():
        out.append(st.pop())

    # Saving output in a file with incremental output number
    
    output_file = "Output.txt"
    output_no = 1

    if os.path.exists(output_file):
        with open(output_file, "r") as f:
            file_data = f.read()
        matches = re.findall(r"Output no\.(\d+)", file_data)
        if matches:
            output_no = int(matches[-1]) + 1

    with open(output_file, "a") as f:
        f.write(f"\nOutput no.{output_no}\n")
        for line in out:
            f.write(line + "\n")

    print(f"Saved as Output no.{output_no} in '{output_file}'")


if __name__ == "__main__":
    main()
