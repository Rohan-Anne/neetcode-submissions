class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # 3 3 4 5
        # s.    e
        people = sorted(people)
        start = 0
        end = len(people) - 1
        boats = 0
        while start < end:
            if people[start] + people[end] <= limit:
                boats += 1
                people[start] = 0
                people[end] = 0
                start += 1
                end -= 1
            else:
                boats += 1
                people[end] = 0
                end -= 1
                    
        if people[start] != 0:
            boats += 1
        return boats
            
            
        