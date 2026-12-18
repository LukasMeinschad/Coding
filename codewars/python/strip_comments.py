""" 
Generate a function that strips all comments from a test 
"""
def strip_comments(strng, markers):
    lines = strng.split("\n") 
    result= []
    for line in lines:
        for marker in markers:
            pos = line.find(marker)
            if pos != -1: # marker found in this line
                line = line[:pos] # keep everything up to the marker
        result.append(line.rstrip())
    return "\n".join(result)