
low = 1
high = 10
attempts = 0

print("Think of a number between 1 and 10.")
print("I will try to guess it!")

while low <= high:
    guess = (low + high) // 2
    attempts += 1
    print("My guess is:", guess)
    feedback = input("Higher, Lower or Correct? ").lower().strip()

    if feedback == "higher":
        low = guess + 1
    elif feedback == "lower":
        high = guess - 1
    elif feedback == "correct":
        print("Correct number:", guess)
        print("Total attempts:", attempts)
        break
    else:
        print("Please enter Higher, Lower or Correct.")
        attempts -= 1
else:
    print("Inconsistent feedback: no number matches the answers.")

"""
EXPLANATION AND THEORY: This practical implements a feedback-driven intelligent guessing agent using binary-search logic
over the range 1 to 10. The variables low and high represent the smallest and largest possible
secret numbers, and attempts counts valid guesses. The agent calculates guess = (low + high) //
2, where // performs integer floor division and gives the midpoint of the remaining range. When
the user replies Higher, the current guess and all smaller values are no longer possible, so low
becomes guess + 1.

When the user replies Lower, the current guess and all larger values are removed, so high
becomes guess - 1. When the user replies Correct, the program prints the guessed number and
total number of valid attempts, then stops with break. Feedback is normalized with lower() and
strip(), and invalid feedback is reported without counting as a guess. If low becomes greater
than high, the loop ends and the program reports inconsistent feedback because no number in the
original range matches all earlier answers.

This is an example of binary search and feedback-based decision making: each valid Higher or
Lower answer removes roughly half of the remaining search range, allowing the secret to be found
in at most four guesses for a range of ten numbers.
"""
