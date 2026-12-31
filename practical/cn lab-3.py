import numpy as np

house_data = np.array([
    [3, 1500, 200000],
    [5, 2500, 350000],
    [6, 3000, 450000],
    [4, 1800, 250000],
    [5, 2700, 400000]
])

filtered_houses = house_data[house_data[:, 0] > 4]

sale_prices = filtered_houses[:, 2]

average_price = np.mean(sale_prices)

print("Average sale price:", average_price)
