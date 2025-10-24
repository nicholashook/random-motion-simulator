import matplotlib.pyplot as plt
import random
import argparse 

def random_walk(walksize):
    sum = 0 #starting point
    for i in range(walksize): #random walk on the number line
        sum += (1 if random.randint(1,2) == 1 else -1)
    return sum

def main(walksize, walks):
    try: 
        walksize = int(walksize)
        walks = int(walks)
    except:
        print("Invalid parameters")
        return
    sum_counter = {}
    for i in range(walks):
        sum = random_walk(walksize)
        try:
            sum_counter[sum] += 1
        except:
            sum_counter[sum] = 1
    sums = list(sum_counter.keys())
    probability = list(sum_counter.values())
    probability = [i / walks for i in probability]
    plt.bar(sums, probability)
    plt.title("(" + str(walksize) + "-step walk)")
    plt.suptitle("One Dimensional Random Walk")
    plt.xlabel("Sums")
    plt.ylabel("Sample Probability (n=" + str(walks) + ")")
    plt.show()

if __name__ == "__main__":
    parsar = argparse.ArgumentParser()
    parsar.add_argument("--walksize", default=8)
    parsar.add_argument("--walks", default =200)
    args = parsar.parse_args()
    main(args.walksize, args.walks)