from map_reader import MapReader

class SquareFinder():
    def __init__(self, tree_map : tuple):
        self.tree_map = tree_map

    def find_trees(self) -> dict[int, list[int]]:
        tree_cords = {}
        
        for i in range(len(self.tree_map)):
            tree_cords[i] = []
            for j in range(len(self.tree_map[i])):
                current_square = self.tree_map[i][j]
                
                if current_square == "#":
                    tree_cords[i].append(j) 
        
        return tree_cords
    
    def find_rectangels(self, tree_cords: dict[int, list[int]]) -> int:
        tree_pairs = {}
        number_of_rectangels = 0
        
        for i in tree_cords.keys():
            trees_row_pos = tree_cords[i]

            for j in range(len(trees_row_pos) - 1):
                
                for k in range(j + 1, len(trees_row_pos)):
                    pair = (trees_row_pos[j], trees_row_pos[k])
                    if pair not in tree_pairs:
                        tree_pairs[pair] = 1
                    else:
                        tree_pairs[pair] += 1
                
                
                

        for key in tree_pairs.keys():
            if tree_pairs[key] > 0:
                for i in range(tree_pairs[key]):
                    number_of_rectangels += i
                    
        
                    
        #print(tree_pairs)
        return number_of_rectangels
   
    
    def find_squares(self, tree_cords: dict[int, list[int]]) -> int:
        tree_pairs = {}
        number_of_squares = 0
        for i in tree_cords:
            trees_row_pos = tree_cords[i]

            for j in range(len(trees_row_pos) - 1):
                for k in range(j + 1, len(trees_row_pos)):   
                    pair = (trees_row_pos[j], trees_row_pos[k])
                    if pair not in tree_pairs:
                        tree_pairs[pair] = set([i])
                    else:
                        tree_pairs[pair].add(i)
        
        for key in tree_pairs:
            width = key[1] - key[0]
            
            for tree_pos in tree_pairs[key]:
                if tree_pos + width in tree_pairs[key]:
                    number_of_squares += 1         
        return number_of_squares
        
                
                
            
    
mp1 = MapReader()    

sf1 = SquareFinder(mp1.read_map("inputdata.txt"))

tree_cords = sf1.find_trees()
print(sf1.find_squares(tree_cords))



