def count_instructions(barcode):
    for i in range(1, len(barcode) + 1):
        pattern = ["?"] * i
        valid = True

        for j in range(len(barcode)):
            if barcode[j] == "?":
                continue

            pos = j % i

            if pattern[pos] == "?":
                pattern[pos] = barcode[j]
            elif pattern[pos] != barcode[j]:
                valid = False
                break

        if valid:
            return i

with open("day04_input.txt", "r") as file:
    barcodes = [line.strip() for line in file]

instructions = 0

for barcode in barcodes:
    instructions += count_instructions(barcode)

print(instructions)
print(count_instructions("".join(barcodes)))
