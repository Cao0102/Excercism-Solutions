recognition = [
"""   
 _ 
| |
|_|
""",
"""   
   
  |
  |
""",
"""   
 _ 
 _|
|_ 
""",
"""   
 _ 
 _|
 _|
""",
"""   
   
|_|
  |
""",
"""   
 _ 
|_ 
 _|
""",
"""   
 _ 
|_ 
|_|
""",
"""   
 _ 
  |
  |
""",
"""   
 _ 
|_|
|_|
""",
"""   
 _ 
|_|
 _|
""" 
]

def convert(input_grid):
    res = []
    if len(input_grid) % 4:
        raise ValueError("Number of input lines is not a multiple of four")
    for i in input_grid:
        if len(i) % 3:
            raise ValueError("Number of input columns is not a multiple of three")
    input_grid = [" "*len(input_grid[1])] + input_grid[:-1]
    for i in range(0, len(input_grid), 4):
        k = ""
        for j in range(0, len(input_grid[i]), 3):
            s = "\n".join([input_grid[l][j:j+3] for l in range(i, i+4)])+"\n"
            if s not in recognition:
                k += "?"
            else:
                k += str(recognition.index(s))
        res.append(k)
    return ",".join(res)

