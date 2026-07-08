import math, random
from solver import solve, solve_wordler
def main():
    with open("words.txt") as f:
        words = [w.strip() for w in f if w.strip()]
    """print(len(words))
    small_pool = words[13900:14000]
    
    solve("place", small_pool)"""

    solve_wordler(words)

if __name__ == "__main__":
    main()