n = 10
# ---------------- Right Angle Triangle ----------------
print("Right Angle Triangle")
for i in range(n):
    for j in range(i + 1):
        print("*", end="")
    print()

# ---------------- Inverse Right Angle Triangle ----------------
print("-" * 50)
print("Inverse Right Angle Triangle")
for i in range(n):
    for j in range(i, n):
        print("*", end="")
    print()

# ---------------- Left Angle Triangle ----------------
print("-" * 50)
print("Left Angle Triangle")
for i in range(n):
    for j in range(i, n):
        print(" ", end="")
    for j in range(i + 1):
        print("*", end="")
    print()

# ---------------- Inverse Left Angle Triangle ----------------
print("-" * 50)
print("Inverse Left Angle Triangle")
for i in range(n):
    for j in range(i + 1):
        print(" ", end="")
    for j in range(i, n):
        print("*", end="")
    print()

# ---------------- Pyramid Triangle ----------------
print("-" * 50)
print("Triangle (Pyramid)")
for i in range(n):
    for j in range(i, n):
        print(" ", end="")
    for j in range(i + 1):
        print("*", end="")
    for j in range(i):
        print("*", end="")
    print()

# ---------------- Inverse Pyramid ----------------
print("-" * 50)
print("Inverse Triangle")
for i in range(n):
    for j in range(i + 1):
        print(" ", end="")
    for j in range(i, n):
        print("*", end="")
    for j in range(i, n - 1):
        print("*", end="")
    print()

# ---------------- Inverse Triangle (Spaced) ----------------
print("-" * 50)
print("Inverse Triangle (Spaced)")
for i in range(n):
    for j in range(i + 1):
        print(" ", end="")
    for j in range(i, n):
        print("* ", end="")
    print()

# ---------------- Diamond ----------------
print("-" * 50)
print("Diamond")

# Upper Half
for i in range(n - 1):
    for j in range(i, n):
        print(" ", end="")
    for j in range(i + 1):
        print("*", end="")
    for j in range(i):
        print("*", end="")
    print()

# Lower Half
for i in range(n):
    for j in range(i + 1):
        print(" ", end="")
    for j in range(i, n):
        print("*", end="")
    for j in range(i, n - 1):
        print("*", end="")
    print()

# ---------------- Double Triangle ----------------
print("-" * 50)
print("Double Triangle")
for i in range(n):
    for j in range(i, n - 1):
        print(" ", end="")
    for j in range(i + 1):
        print("* ", end="")
    for j in range(i, n - 1):
        print("  ", end="")
    for j in range(i + 1):
        print("* ", end="")
    print()



