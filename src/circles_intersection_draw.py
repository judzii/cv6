import matplotlib.pyplot as plt


def draw_data(circle_1, circle_2):
    fig, ax = plt.subplots()

    c1 = plt.Circle((circle_1["x"], circle_1["y"]), circle_1["r"],
                    fill=False, color="blue")
    c2 = plt.Circle((circle_2["x"], circle_2["y"]), circle_2["r"],
                    fill=False, color="red")

    ax.add_patch(c1)
    ax.add_patch(c2)

    all_x = [circle_1["x"] - circle_1["r"], circle_1["x"] + circle_1["r"],
             circle_2["x"] - circle_2["r"], circle_2["x"] + circle_2["r"]]
    all_y = [circle_1["y"] - circle_1["r"], circle_1["y"] + circle_1["r"],
             circle_2["y"] - circle_2["r"], circle_2["y"] + circle_2["r"]]

    margin = 1
    ax.set_xlim(min(all_x) - margin, max(all_x) + margin)
    ax.set_ylim(min(all_y) - margin, max(all_y) + margin)

    ax.set_aspect("equal")
    ax.grid(True)
    plt.show()