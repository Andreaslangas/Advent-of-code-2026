from part1 import Train

class PathImprover():
    def __init__(self):
        self.current_r = 0
        self.current_o = 0
        self.current_y = 0
        self.current_g = 0
        self.current_b = 0
        self.current_v = 0
        self.colors_set = 0


    def reset_colors(self):
        self.current_r = 0
        self.current_o = 0
        self.current_y = 0
        self.current_g = 0
        self.current_b = 0
        self.current_v = 0 
        self.colors_set = 0 


    def new_path(self, path: str, waypoints : str) -> str:
        improved_path = "r"
        len_oldpath = len(path)
        count = 0

        while len(improved_path) != len_oldpath:
            self.reset_colors() 

            while self.colors_set < 6:
                if count == len(waypoints):
                    count = 0

                match waypoints[count]:
                    case "r":
                        if not self.current_r:
                            self.current_r = 1
                            self.colors_set += 1        
                    case "o":
                        #print("O")
                        if not self.current_o:
                            self.current_o = 1
                            self.colors_set += 1
                    case "y":
                        if not self.current_y:
                            self.current_y = 1
                            self.colors_set += 1
                    case "g":
                        if not self.current_g:
                            self.current_g = 1
                            self.colors_set += 1
                    case "b":
                        if not self.current_b:
                            self.current_b = 1
                            self.colors_set += 1
                    case "v":
                        if not self.current_v:
                            self.current_v = 1
                            self.colors_set += 1
                
                if self.colors_set == 6:
                    improved_path += waypoints[count]
                count +=  1
        return improved_path

p_i = PathImprover()

old_path = "vrvbvg"
waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

print(p_i.new_path(old_path, waypoints)) 


