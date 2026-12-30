import numpy as np
import math

PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    # 2) Perform linear regression on the detrended data.
    # 3) Predict day 15's base consumption.
    # 4) Add the day 15 fluctuation back.
    # 5) Round, then add a 5% safety margin (rounded up).
    # 6) Return the final integer.
    
    # 1)
    y = np.array(consumption_data)
    f_i = 10 * np.sin(2*PI*np.arange(1,11)/10)
    y_detrended = y - f_i

    # 2)
    m, b = np.polyfit(np.arange(1,11), y_detrended, 1)
    
    # 3)
    y_15 = m * 15 + b

    # 4)
    y_15 += 10 * np.sin(2*PI*15/10)

    # 5)
    rounded_y_15 = round(y_15)
    margin = rounded_y_15 * 1.05

    # 6)
    return math.ceil(margin)
