
class MapReader():
    
    def read_map(self, map_file: str) -> tuple:
        final_map = []
        
        with open(map_file, "r") as f:
            for line in f:
                row = tuple(line.strip())
                final_map.append(row)
        return tuple(final_map)
                    
                    
m1 = MapReader()

print(m1.read_map("test.txt"))

                    
        