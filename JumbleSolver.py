# importing libraries
import os.path
import time

# global constants
PRIMES = [   2,  3,  5,  7, 11, 13, 17, 19, 23, 29, 
            31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
            73, 79, 83, 89, 97, 101, 103, 107, 109, 113 ]
ALPHABET = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

# hash function
def h(s, mod = 10007):
    lowerCase = s.lower()
    indexStorage = []
    result = 1
    for i in range(len(lowerCase)):
        for j in range(len(ALPHABET)):
            if lowerCase[i] == ALPHABET[j]:
                indexStorage.append(j)

    for item in indexStorage:
        result *= PRIMES[item]
    return result % mod

# main program
def main():
    # creating the dictionaries
    dict5 = {}
    dict6 = {}
    count5 = 0
    count6 = 0
    totalLines = 0
    while True:
        inputFile = input("Enter the wordlist filename ")
        if not os.path.isfile(inputFile):
            print("File does not exist. Try again!")
            print()
            continue
        else:
            wordFile = open(inputFile, "r")
            line = wordFile.readline().strip()
            while line:
                if len(line) == 5:
                    count5 += 1
                    key = h(line)
                    if key not in dict5:
                        dict5[key] = [line]
                    else:
                        dict5[key].append(line)
                elif len(line) == 6:
                    count6 += 1
                    key = h(line)
                    if key not in dict6:
                        dict6[key] = [line]
                    else:
                        dict6[key].append(line)
                line = wordFile.readline().strip()
                totalLines += 1

        # printing output
        print(f"Creating dictionaries from file: {inputFile}\n")

        rows = [
            ("Total words found", totalLines),
            ("Words of length 5", count5),
            ("Dictionary(5) buckets", len(dict5)),
            ("Words of length 6", count6),
            ("Dictionary(6) buckets", len(dict6)),
        ]

        width = max(len(label) for label, _ in rows)

        for label, value in rows:
            print(f"{label:<{width}}  {value:>10,}")
        print()
        break

    # loop to accept jumbles and find corrosponding words
    while True:
        jumble = input("Enter a scrambled word (or EXIT): ")
        # this piece is for exiting and handling illegal jumbles
        start = time.time()
        if jumble == "EXIT" or jumble == "exit":
            print("Thanks for playing!  Goodbye.")
            print()
            break
        elif not jumble.isalpha():
            print("Word contains illegal characters. Try again")
            print()
            continue
        elif (len(jumble) != 5) and (len(jumble) != 6):
            print("Word must be 5 or 6 characters long. Try again")
            print()
            continue
        # actual solving of jumble
        else:
            numComparisons = 0
            if len(jumble) == 5:
                dictionary = dict5
            else:
                dictionary = dict6
            answer = ""
            comparisons = dictionary.get(h(jumble), [])
            for item in comparisons:
                numComparisons += 1
                if sorted(item) == sorted(jumble):
                    answer = item
                    break
            end = time.time()
            # printing the output
            if not answer == "":
                print("Found word: " + answer)
                print("Solving this jumble took %2.5f seconds" % (end - start))
                print("Comparisons made: " + str(numComparisons))
                print()
            else:
                print("Sorry.  I can't solve this jumble!  Try again.")
                print("Solving this jumble took %2.5f seconds" % (end - start))
                print("Comparisons made: " + str(numComparisons))  
                print()
            continue       
main()