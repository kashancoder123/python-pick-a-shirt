# Shirts in basket
red = 2
blue = 4
white = 9
total = red
# First shirt is blue (then replace)
# So total stays the same

# (a) Second shirt is red given first is blue
second_red = red / total

print("Part (a)")
print("Second shirt is red =", second_red)

# (b) Second shirt is red and First  shirt is blue
first_blue = blue / total
both = first_blue * second_red

print("\nPart (b)")
print("First blue and second red = ", both)