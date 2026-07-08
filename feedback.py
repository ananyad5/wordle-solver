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







