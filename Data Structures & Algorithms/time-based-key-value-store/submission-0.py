class TimeMap:

    def __init__(self):

        self.store={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key]=[[],[]]
        self.store[key][0].append(timestamp)
        self.store[key][1].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        times = self.store[key][0]
        values = self.store[key][1]

        l = 0
        r = len(times) - 1
        answer = -1

        while l <= r:
            mid = (l + r) // 2

            if times[mid] <= timestamp:
                answer = mid
                l = mid + 1
            else:
                r = mid - 1

        if answer == -1:
            return ""

        return values[answer]
        
