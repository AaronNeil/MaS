import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

distributions = ['Beta', 'Binomial', 'Exponential', 'Gamma', 'Lognormal', 'Normal', 'Poisson', 'Uniform', 'Triangular', 'Weibull']
colors = ['crimson', 'gold', 'cornflowerblue', 'darkorange', 'limegreen', 'purple', 'coral', 'teal', 'salmon', 'navy']

# NOTE:
"""
beta looks bad (maybe wrong implementation or data sucks, still not sure)
no weibull and triangular data yet
"""

def main():
    df = pd.read_csv("data/combined_dataset.csv")
    print(df.head())
    while True:
        user_input = input("\nChoose which distribution to show:\n[0] beta\t[1] binomial\t[2] exponential\n[3] gamma\t[4] lognormal\t[5] normal\n[6] poisson\t[7] uniform\t[8] triangular\n[9] weibull\t[q] quit\n")
        if user_input.lower() == "q":
            break
        try:
            num = int(user_input)
            if (0 <= num <= 9):
                data = df.iloc[:, num].dropna()
                plt.figure(figsize=(12, 6))
                if distributions[num] in ['Binomial', 'Poisson']:
                    bins = np.arange(0, int(data.max()) + 2)
                    plt.hist(data, bins=bins, density=True, color=colors[num], alpha=0.7, edgecolor='black')
                elif distributions[num] == 'Beta':
                    plt.hist(data, bins=25, density=True, color=colors[num], range=(0,1), alpha=0.7, edgecolor='black')
                    plt.xlim(-0.05, 1.05)
                else:
                    plt.hist(data, bins='auto', density=True, color=colors[num], alpha=0.7, edgecolor='black')
                plt.title(f'{distributions[num]} Distribution Histogram')
                plt.xlabel('Value')
                plt.ylabel('Density')
                plt.tight_layout()
                plt.grid(True, alpha=0.3)
                plt.show()
            else:
                print("[ERROR] Enter 0-9 only")
        except ValueError:
            print("[ERROR] Invalid Input")


if __name__=="__main__":
    main()