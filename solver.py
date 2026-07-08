
import math
from collections import defaultdict
from feedback import get_feedback


def entropy_for_guess(guess, possible_words):
    pattern_counts = defaultdict(int)
    for target in possible_words:
        pattern = get_feedback(guess, target)
        pattern_counts[pattern] += 1

    total = len(possible_words)
    entropy = 0.0
    for i in pattern_counts.values():
        p = i/total
        entropy -= p * math.log2(p)
    
    return entropy

def best_guess(possible_words, guess_pool=None):
    if guess_pool is None:
        guess_pool = possible_words

    best_word = None

    best_entropy = -1

    for guess in guess_pool:
        e = entropy_for_guess(guess, possible_words)
        if e> best_entropy:
            best_entropy = e
            best_word = guess
    
    return best_word, best_entropy

def filter_words(guess, feedback, words):
    """
    keep only the wordst that produce the feedback if 
    theat particular guess is played
    """
    good_words = []



    for w in words:
        if feedback == get_feedback(guess, w):
            good_words.append(w)
    return good_words


def solve(secret, words):
    possible_words = words.copy()

    guesses = 0

    while True:
        guesses += 1

        guess, entropy = best_guess(possible_words, possible_words)
        feedback = get_feedback(guess, secret)
        print(f"Guess {guesses}: {guess} -> {feedback}")

        if feedback == "GGGGG":
            print("Solved in", guesses, "guesses!")
            break
        possible_words = filter_words(guess, feedback, possible_words)

        if guesses >6:
            print("too many guesses")
            break

def solve_wordler(words):
    possible_words= words.copy()
    guesses= 0 
    first_guess = "tares"
    while True:
        
        guesses += 1
        if guesses == 1:
            guess = first_guess
            entropy = 6.16
        else:   

            guess, entropy = best_guess(possible_words, possible_words)
        print(f"\nGuess {guesses}: try '{guess}' (entropy: {entropy:.2f})")
        print(f"({len(possible_words)} words remaining)")

        feedback = input("Enter feedback (G/Y/B): ").strip().upper()

        if feedback == "GGGGG":
            print(f"Solved in {guesses} guesses!")
            break

        possible_words = filter_words(guess, feedback, possible_words)

        if not possible_words:
            print("No words match that feedback")
            break

        if guesses > 6:
            print("Out of guesses.")
            break