import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# TODO:
"""
--o Exponential distribution 
o Lognormal distribution
--o Normal distribution 
o Gamma distribution
--o Poisson distribution 
o Beta distribution
--o Binomial distribution 
o Weibull distribution
o Triangular distribution 
--o Uniform distribution
"""

# Assumption of Steps
"""
get data from kaggle via api or smthng || Generate data via numpy
turn data to csv and save it in src/.
get data from csv and read data via panda
show histogram via matplotlib using data from panda
yipee output
"""


"""
Sample usage of matplotlib:

x = np.random.normal(170, 10, 250)

plt.hist(x)
plt.show()
"""


def exponential_distribution():
    print("0")

def lognormal_distribution():
    print("1")

def normal_distribution():
    print("2")

def gamma_distribution():
    print("3")

def poisson_distribution():
    print("4")

def beta_distribution():
    print("5")

def binomial_distribution():
    print("6")

def weibull_distribution():
    print("7")

def triangular_distribution():
    print("8")

def uniform_distribution():
    print("9")


#  check what distribution to show 
def check_distribution(input):
    match input:
        case "0":
            exponential_distribution()
        case "1":
            lognormal_distribution()
        case "2":
            normal_distribution()
        case "3":
            gamma_distribution()
        case "4":
            poisson_distribution()
        case "5":
            beta_distribution()
        case "6":
            binomial_distribution()
        case "7":
            weibull_distribution()
        case "8":
            triangular_distribution()
        case "9":
            uniform_distribution()
        case _:
            print("[ERROR] No match case found")




def main():
    user_input = input("Choose which distribution to show:\n[0]exponential\n[1]lognormal\n[2]normal\n[3]gamma\n[4]pisson\n[5]beta\n[6]binomial\n[7]weibull\n[8]triangular\n[9]uniform\n\n")
    check_distribution(user_input)



if __name__=="__main__":
    main()