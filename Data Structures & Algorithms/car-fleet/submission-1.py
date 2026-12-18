class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        number_of_fleets = 1
        cars = list(zip(position, speed))
        cars.sort(reverse = True)

        previous_time = (target - cars[0][0]) / cars[0][1]
        for i in range(1, len(cars)):
            current_car = cars[i]
            current_time = (target - current_car[0]) / current_car[1]

            if current_time > previous_time:
                number_of_fleets += 1
                previous_time = current_time
        
        return number_of_fleets