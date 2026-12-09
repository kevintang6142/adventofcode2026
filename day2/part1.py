with open("input.txt", "r") as input:
    moves = input.readline()
    
sequence = "roygbv"

currentPosition = "r"
distance = 0

for move in moves:
    if move in sequence:
        difference = sequence.index(move) - sequence.index(currentPosition)
        if difference > 0:
            distance += difference
        else:
            distance += len(sequence) + difference
        currentPosition = move

print(distance)