class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(list)  # {key: [(timestamp, value)]}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        # print(key, timestamp, self.time_map)

        left, right = 0, len(self.time_map[key]) - 1
        while left < right:
            mid = (left + right) // 2
            # print(left, mid, right)
            if self.time_map[key][mid][0] <= timestamp < self.time_map[key][mid + 1][0]:
                return self.time_map[key][mid][1]
            elif self.time_map[key][mid][0] > timestamp:
                right = mid - 1
            else:
                left = mid + 1
        return self.time_map[key][left][1] if self.time_map.get(key) and self.time_map[key][left][0] <= timestamp else ""
        