import matplotlib.pyplot as plt

from use_signal_ops import values


def load_signal_from_txt(path):
    values = []
    with open(path) as f:
        for line in f:
            values.append(float(line.strip()))
    return values

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    return sum(values) / len(values)

def plot_signal(values):
    plt.plot(values)
    plt.title("signal")
    plt.xlabel("alal")
    plt.ylabel("iuiu")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    values = load_signal_from_txt("ekg_signal.txt")

    print("Min:", signal_min(values))
    print("Max:", signal_max(values))
    print("Avg:", signal_avg(values))

    plot_signal(values)
