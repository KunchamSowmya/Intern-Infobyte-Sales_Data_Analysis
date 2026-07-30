import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

def clean_data(df):

    df.drop_duplicates(inplace=True)

    df.dropna(inplace=True)

    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(
            df['Order Date'],
            format='%d/%m/%Y'
        )

    return df