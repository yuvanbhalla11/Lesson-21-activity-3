start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

squares = []
even_squares = []
odd_squares = []

for i in range(start, end + 1):
    sq = i * i
    squares.append(sq)
    
    if sq % 2 == 0:
        even_squares.append(sq)
    else:
        odd_squares.append(sq)

print("\nAll square values:", squares)
print("Even square values:", even_squares)
print("Odd square values:", odd_squares)
