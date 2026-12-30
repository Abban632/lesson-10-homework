# ================================
# POWER CALCULATOR
# ================================

print("=== Power Calculator ===")

# ---------- PART 1: ask the two questions ----------
base = int(input("Enter your base:  "))
exponent = int(input("enter the power for the number:  "))

# ---------- PART 2: the running total ----------
# YOUR CODE HERE
# Create a variable called  result  and start it at 1.
result = 1

# ---------- PART 3 + 4: the loop that multiplies ----------
# YOUR CODE HERE
for i in range(1, exponent + 1):
    result = result * base
    print("Step",i,": result =",result)



# ---------- PART 5: the answer ----------
print("\nAnswer",base,"the power of",exponent,"=",result)