from collections import defaultdict
import math

def get_feedback(guess:str, target:str) -> str:
    """
    This returns a XXXXX string with letters:
    G = Correct letter and correct place
    Y = correct letter, wrong palce
    B = Not in word
    """

    s = defaultdict(int)
    feed = feed = [""] * 5

    for i in target:
        s[i] += 1

    for k in range(len(guess)):
        if guess[k] == target[k]:
            s[guess[k]] -=1
            feed[k] = "G"
    for k in range(len(guess)):
        if feed[k] == "G":
            continue
        elif s[guess[k]] > 0:
            
            s[guess[k]] -= 1
            
            feed[k] = "Y"
        else:
            feed[k] = "B"
    return "".join(feed)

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



def main():
    with open("words.txt") as f:
        words = [w.strip() for w in f if w.strip()]

    small_pool = words[13900:14000]
    
    solve("place", small_pool)

main()

