from itertools import permutations

# ---------- Step 1: Input ----------
first_word = input("Enter first word: ").upper()
second_word = input("Enter second word: ").upper()
result_word = input("Enter result word: ").upper()

# ---------- Step 2: Collect unique letters ----------
letters = []
for c in first_word + second_word + result_word:
    if c not in letters:
        letters.append(c)

# Check if more than 10 letters
if len(letters) > 10:
    print("Too many unique letters! Cannot assign digits 0-9.")
    exit()

# ---------- Step 3: Leading letters cannot be 0 ----------
leading_letters = [first_word[0], second_word[0], result_word[0]]

# ---------- Step 4: Digits ----------
digits = range(10)

# ---------- Step 5: Solve ----------
solutions = []

for perm in permutations(digits, len(letters)):
    mapping = {}
    for i in range(len(letters)):
        mapping[letters[i]] = perm[i]
   
    # Skip if leading letters are 0
    if any(mapping[l] == 0 for l in leading_letters):
        continue
   
    # Convert words to numbers
    num1 = 0
    for c in first_word:
        num1 = num1 * 10 + mapping[c]
   
    num2 = 0
    for c in second_word:
        num2 = num2 * 10 + mapping[c]
   
    num_result = 0
    for c in result_word:
        num_result = num_result * 10 + mapping[c]
   
    # Check sum
    if num1 + num2 == num_result:
        solutions.append((mapping.copy(), num1, num2, num_result))

# ---------- Step 6: Display ----------
if solutions:
    print("\nAll possible solutions:\n")
    for idx, (mapping, num1, num2, num_result) in enumerate(solutions, start=1):
        print(f"Solution {idx}:")
        for k, v in mapping.items():
            print(f"{k} = {v}")
        print(f"{first_word} + {second_word} = {result_word}")
        print(f"{num1} + {num2} = {num_result}\n")
else:
    print("No solution found.")
