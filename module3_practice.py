import pandas as pd
import numpy as np
prices = [200, 300, None, 400, 5000, 250]
data = pd.Series(prices)
data_clean = data.dropna()
print("Clean prices:" , list(data_clean))
