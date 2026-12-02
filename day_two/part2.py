from part1 import Train

class PathImprover():
    def __init__(self):
        self.color_stats = {}
        self.color_remaining = {"r": 0, "y": 0, 
                                "b": 0, "g": 0,
                                "v": 0, "o": 0}
        self.counter = 0
        self.colors_set = 0


    def reset_colors(self) -> None:
        self.color_stats.clear() 
        self.colors_set = 0
        self.counter = 0
        
    def old_path_data_load(self, path: str) -> None:
        for i in path: 
            self.color_remaining[i] += 1 

    def new_path(self, path: str, waypoints : str) -> str:
        improved_path = ""
        path_length = len(path)
        waypoints_len = len(waypoints)
        count = 0
        self.old_path_data_load(path)
        
        while len(improved_path) < path_length:
            count = (count + 1)  % waypoints_len     
            key = waypoints[count] 
            self.counter += 1

            if key not in self.color_stats.keys():
                self.colors_set += 1
                self.color_stats[key] = self.counter                   
                    
            if self.colors_set == 6:
                while True:
                    current_max = max(self.color_stats, key = self.color_stats.get)
                                   
                    if self.color_remaining[current_max] > 0:
                        self.color_remaining[current_max] -= 1
                        self.reset_colors()
                        improved_path += current_max
                        break
                    else:
                        self.color_stats[current_max] = 0
                             
        return improved_path

p_i = PathImprover()
t1 = Train()

old_path = "rvgovgoggygrgovoogogoygoryryorgyyrrgoygggrvrrvroggrgyrgvoggrygroggrygovrogorggvvoorrggoggrvgoogrggrvyororroovrgvrgroggoyogggvorggyvrovyrrgrorvygggrgvrrgrgroggvvoggyvvrygrogygyyooyvgggogoggygrorooyogrvrggvrrggorogryorrrggogrrrrvyvrrorrrogoygvggvogorgrrvogygroyrygrvooggrrovvoryvorggvyyyrorrgyoorrorrgvrvoggroorovggrgvgrvrgorryogoygvvgoyrrorgrvgyvogorygyrgoorovorgrrrrroyggrvrggyggorgrorgrogvgrrgyrvvygrgyorororggrvyvyooorgggrrygryvoogygggrrryvoyorvvyrgrvogrgggggggovorgvrroyvgvorrrryggogryyoogvyogyrvrrrooogrvorgyogroyoroogroyvgvygovooggrrrrrovrrorggvrggggggyvyvgggoororoorryrgyrgrrvrygogoyggorgyrvgorrrgorgrggoogyyyvgyoroyyyroyogrrvrrggryryyoygogyygrrvrvgrororogvrgggyyvvoovyoryrgooyvyrooyvvogyvrgrrorovygovyoyovygygoygyvgyrvgryorvgrgyvyoogrryyrvrvgrrvrgogorrooooggroryyrgrvyogorrgyyyroyoooorvrooryvogororovyrgyovyggoorrrvgroororgvrvygrgoryrggyoggoggyroogvygooyoggorgovvvoorogvvrogrygrrvgyggorogryrogrovrgrgogygrvyggvyogrgrgogggygoorggovg"
waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

improved_path = p_i.new_path(old_path, waypoints)
print("Improved path found: ", improved_path) 
print(t1.run_train(waypoints, improved_path))


