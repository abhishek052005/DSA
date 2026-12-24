import pandas as pd

def big_countries(world: pd.DataFrame) -> pd.DataFrame:
    
    df1 = world[(world["population"] >= 25000000) | (world["area"] >= 3000000)]
    df = df1.drop(columns=["continent","gdp"])
    return df

    