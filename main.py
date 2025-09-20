a = (1,2,3,4,5)
a1 = list(a)
a2 = (reversed(a1))
if a2 == reversed(a1):
    print("Flip Flop")
else:
    print("Not Flip Flop")