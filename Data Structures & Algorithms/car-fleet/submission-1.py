class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(pos, s) for pos, s in sorted(zip(position, speed), key=lambda x: x[0])]  # (위치, 속도)
        times = [(target - pos) / s for pos, s in cars]
        result = 0
        while times:
            t = times.pop()
            while times and times[-1] <= t:
                times.pop()
            result += 1
        
        return result