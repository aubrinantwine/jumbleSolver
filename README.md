# Jumble Solver
 
A command-line Python program that unscrambles 5 or 6 letter words. It loads a wordlist into hash-based dictionaries, then solves each jumble with a hash lookup instead of scanning the entire wordlist.
 
## How It Works

1. **Prime-product hashing.** Each letter `a`–`z` is assigned one of the first 26 prime numbers. A word's hash is the product of its letters' primes, taken modulo `10007`.
2. **Bucketed dictionaries.** When the wordlist is loaded, 5 and 6 letter words are stored in two separate dictionaries (`dict5`, `dict6`), keyed by hash. Each key maps to a bucket (list) of words.
3. **Lookup and verification.** To solve a jumble, the program hashes it and pulls only the matching bucket. Each candidate is verified by comparing sorted letters against the jumble. The first verified match is returned.
 
## Features

- Loads any plain-text wordlist (one word per line)
- Case-insensitive input
- Input validation (letters only, length of 5 or 6)
- Reports load statistics: total words, words per length, and bucket counts
- Reports solve time and number of comparisons for every jumble
 
## Requirements
 
- Python 3.6+ (uses f-strings)
- No third-party packages. Only the standard library (`os.path`, `time`) is used.
 
## Usage
 
```bash
python JumbleSolver.py
```
 
1. Enter the path to your wordlist file when prompted. The program keeps asking until it finds a file that exists.
2. Enter scrambled words one at a time.
3. Type `EXIT` (or `exit`) to quit.
 
### Example Session
 
The counts below are illustrative and will vary with your wordlist.
 
```
Enter the wordlist filename wordlist
Creating dictionaries from file: wordlist
 
Total words found           113,810
Words of length 5             8,258
Dictionary(5) buckets         4,592
Words of length 6            14,375
Dictionary(6) buckets         6,873
 
Enter a scrambled word (or EXIT): tpyhno
Found word: python
Solving this jumble took 0.00012 seconds
Comparisons made: 1
 
Enter a scrambled word (or EXIT): abc
Word must be 5 or 6 characters long. Try again
 
Enter a scrambled word (or EXIT): xqzvj
Sorry.  I can't solve this jumble!  Try again.
Solving this jumble took 0.00003 seconds
Comparisons made: 0
 
Enter a scrambled word (or EXIT): EXIT
Thanks for playing!  Goodbye.
```
 
## Files
 
```
.
├── JumbleSolver.py   # main program
├── wordlist          # wordlist used to build the dictionaries
└── README.md
