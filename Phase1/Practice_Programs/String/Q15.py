#Q15. Can you find a slice expression that returns an empty string from 'PYTHON'? Find two different ways

s="PYTHON"

print(s[2:2])

print(s[4:2])

print(s[1:4:-1])



# Start equals stop: s[2:2] — stops immediately where it starts.

# Start greater than stop (positive step): s[4:2] — cannot move forward from index 4 to 2.

# Direction mismatch (negative step): s[1:4:-1] — cannot step backward from index 1 to 4.