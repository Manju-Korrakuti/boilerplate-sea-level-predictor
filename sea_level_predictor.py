import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():

    # 1. Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    fig, ax = plt.subplots()

    ax.scatter(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # 3. Create first line of best fit
    res = linregress(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    years = np.arange(
        df['Year'].min(),
        2051
    )

    ax.plot(
        years,
        res.intercept + res.slope * years,
        color='red'
    )

    # 4. Create second line of best fit
    recent_df = df[df['Year'] >= 2000]

    res_recent = linregress(
        recent_df['Year'],
        recent_df['CSIRO Adjusted Sea Level']
    )

    recent_years = np.arange(
        2000,
        2051
    )

    ax.plot(
        recent_years,
        res_recent.intercept + res_recent.slope * recent_years,
        color='green'
    )

    # 5. Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    # 6. Save plot and return figure
    plt.savefig('sea_level_plot.png')

    return plt.gca()
