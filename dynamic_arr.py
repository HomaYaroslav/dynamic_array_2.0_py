import ctypes
import math
import matplotlib.pyplot as plt


class DynamicArray:
    def __init__(self, strategy_type, initial_capacity=8, my_number=8):
        self.n = 0
        self.capacity = initial_capacity
        self.strategy_type = strategy_type
        self.my_number = my_number
        self.resize_count = 0
        self.A = (self.capacity * ctypes.py_object)()

    def append(self, obj):
        if self.n == self.capacity:
            self._resize(self._get_new_capacity())
        self.A[self.n] = obj
        self.n += 1

    def _get_new_capacity(self):
        if self.strategy_type == 1:
            return self.capacity * 2

        elif self.strategy_type == 2:
            factor = 1 + self.my_number / 10
            return math.ceil(self.capacity * factor)

        elif self.strategy_type == 3:
            factor = 1 + (self.my_number / 10) / math.log2(self.n + 2)
            return math.ceil(self.capacity * factor)

    def _resize(self, new_capacity):
        B = (new_capacity * ctypes.py_object)()
        for i in range(self.n):
            B[i] = self.A[i]
        self.A = B
        self.capacity = new_capacity
        self.resize_count += 1



MY_NUMBER = 8
limits = [10_000, 100_000, 1_000_000]
initial_capacities = [8, 32, 128]
strategies = [1, 2, 3]

results = []


for limit in limits:
    for init_cap in initial_capacities:
        for strategy in strategies:
            arr = DynamicArray(strategy, init_cap, MY_NUMBER)
            unused_history = []

            for i in range(limit):
                arr.append(i)
                unused_percent = (arr.capacity - arr.n) / arr.capacity * 100
                unused_history.append(unused_percent)

            avg_unused = sum(unused_history) / len(unused_history)

            results.append({
                "strategy": strategy,
                "limit": limit,
                "initial_capacity": init_cap,
                "resizes": arr.resize_count,
                "avg_unused": avg_unused,
                "history": unused_history
            })

            print(
                f"Strategy {strategy}, "
                f"Limit={limit}, "
                f"InitCap={init_cap} -> "
                f"Resizes={arr.resize_count}, "
                f"Avg unused={avg_unused:.2f}%"
            )

for limit in limits:
    for init_cap in initial_capacities:
        plt.figure(figsize=(10, 6))

        for r in results:
            if r["limit"] == limit and r["initial_capacity"] == init_cap:
                plt.plot(
                    r["history"],
                    label=f"Strategy {r['strategy']} (resizes={r['resizes']})"
                )

        plt.title(
            f"Unused memory vs size\n"
            f"Elements={limit}, Initial capacity={init_cap}"
        )
        plt.xlabel("Number of elements")
        plt.ylabel("Unused memory (%)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()
