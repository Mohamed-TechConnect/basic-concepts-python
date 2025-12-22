# waht will be program output

class Score:
    def __init__(self, name, points):
        self.name = name
        self.points = points

    def __str__(self):
        return f"Name: {self.name}, Points: {self.points}"
    
    def __add__(self, other):
        total_points = self.points + other.points
        return Score('Total', total_points) 
    
    def __lt__(self, other):
        return self.points < other.points
    

s1 = Score("Player1", 40)
s2 = Score("Player2", 60)
comibined_score = s1 + s2
print(s1)
print(s2)
print(comibined_score)

if(s1 < s2):
    print(f"{s2.name} has more points than {s1.name}")
else:
    print(f"{s1.name} has more points than {s2.name}")
