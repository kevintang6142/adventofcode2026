with open("input.txt", "r") as input:
    moves = input.readline()

sequence = "roygbv"
optimalOrder = sequence[0] + sequence[::-1][:len(sequence) - 1]
orderDict = {c: i for i, c in enumerate(optimalOrder)}
moves = sorted(moves, key=lambda c: orderDict.get(c))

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