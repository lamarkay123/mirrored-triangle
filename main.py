def mirrored_triangle(rows):
    # Validate input
    if not isinstance(rows, int) or rows <= 0:
        print("Please enter a positive integer for rows.")
        return

    for i in range(1, rows + 1):
        # Print spaces first to create the mirrored effect
        print(" " * (rows - i) + "*" * i)
row = int(input("Enter the number of rows: "))
mirrored_triangle(row)