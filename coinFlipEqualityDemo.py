"""
There is a Veritasium video in which he sets a scenerio where someone will flip a coin a certain number of times, 
and if the ratio of heads to tails is 50/50 you live. The question he poses is: how many times do you ask them to flip the coin?
While someone might say a very large number because the longer you go the more it trends toward 50/50, the correct answer is
twice because that will result in a 50/50 ratio more often than any other number of flips.

This program was written to demonstrate that by flipping coins until the ratio is 50/50 and tracking how many flips it took.
Running the program will prove that two shows up more than any other number. It's also very satisfying to watch, especially on 
one that takes a while. Enjoy.
"""

import random
import time


coin = ["Heads", "Tails"]


print("  Heads      Tails    |   Run")

for i in range(100):
    headsCount = 0
    tailsCount = 0
    runNumb = 0

    while True:
        read = random.choice(coin)
        runNumb += 1

        if read == "Heads":
            headsCount += 1
        else:
            tailsCount += 1

        headsPercent = (headsCount / (headsCount + tailsCount))*100
        tailsPercent = 100 - headsPercent

        print(f"\r{headsPercent:.5f} : {tailsPercent:.5f}   |   {runNumb}", end="", flush=True)

        if tailsPercent == 50.00000:
            break
        
        time.sleep(1 / runNumb)

    print()