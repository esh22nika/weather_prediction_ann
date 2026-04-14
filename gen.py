import numpy as np
import pandas as pd

np.random.seed(42)

N = 12000
data = []

for i in range(N):

    r = np.random.rand()

    # Slightly reduced shared seasonal noise
    seasonal_shift = np.random.normal(0, 0.7)

    if r < 0.2:
        label = "Sunny"
        temp = np.random.normal(32 + seasonal_shift, 2.2)
        humidity = np.random.normal(62, 8)
        rainfall = max(0, np.random.normal(1, 4))
        wind = np.random.normal(3.5, 2)
        radiation = np.random.normal(285, 35)
        pressure = np.random.normal(1012, 4)

    elif r < 0.4:
        label = "Cloudy"
        temp = np.random.normal(30 + seasonal_shift, 2.4)
        humidity = np.random.normal(75, 7)
        rainfall = max(0, np.random.normal(5, 8))
        wind = np.random.normal(4.5, 2)
        radiation = np.random.normal(215, 40)
        pressure = np.random.normal(1009, 4)

    elif r < 0.6:
        label = "Rain"
        temp = np.random.normal(27.5 + seasonal_shift, 2.2)
        humidity = np.random.normal(88, 5)
        rainfall = max(0, np.random.normal(42, 18))
        wind = np.random.normal(6.8, 2.5)
        radiation = np.random.normal(145, 40)
        pressure = np.random.normal(1004, 5)

    elif r < 0.8:
        label = "Humid"
        temp = np.random.normal(29 + seasonal_shift, 2.3)
        humidity = np.random.normal(91, 4)
        rainfall = max(0, np.random.normal(7, 7))
        wind = np.random.normal(3.8, 1.8)
        radiation = np.random.normal(185, 35)
        pressure = np.random.normal(1008, 4)

    else:
        label = "Storm"
        temp = np.random.normal(26.5 + seasonal_shift, 2.4)
        humidity = np.random.normal(93, 4)
        rainfall = max(0, np.random.normal(65, 22))
        wind = np.random.normal(10.5, 3)
        radiation = np.random.normal(110, 35)
        pressure = np.random.normal(999, 6)

    data.append([
        temp,
        humidity,
        rainfall,
        wind,
        radiation,
        pressure,
        label
    ])


df = pd.DataFrame(
    data,
    columns=[
        "Temperature",
        "Humidity",
        "Rainfall",
        "WindSpeed",
        "SolarRadiation",
        "Pressure",
        "WeatherState"
    ]
)

# Reduce label noise from 6% → 3.5% (keeps realism but improves separability)
noise_fraction = 0.035
num_noisy = int(len(df) * noise_fraction)

noise_indices = np.random.choice(df.index, num_noisy, replace=False)

possible_labels = ["Sunny", "Cloudy", "Rain", "Humid", "Storm"]

for idx in noise_indices:
    current_label = df.loc[idx, "WeatherState"]
    new_label = np.random.choice(
        [l for l in possible_labels if l != current_label]
    )
    df.loc[idx, "WeatherState"] = new_label


df.to_csv("mumbai_weather.csv", index=False)

print(df["WeatherState"].value_counts())