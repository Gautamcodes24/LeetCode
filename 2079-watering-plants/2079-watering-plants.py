class Solution:
    def wateringPlants(self, plants: list[int], capacity: int) -> int:
        curr_cap = capacity
        steps = 0
        for indx , plant in enumerate(plants):
            if curr_cap < plant:
                # Round trip between river (-1) and current plant index (indx)
                steps += indx  * 2
                curr_cap = capacity
            steps += 1
            curr_cap -= plant
        return steps


        