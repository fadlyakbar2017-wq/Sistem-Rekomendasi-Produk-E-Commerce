import pandas as pd

# load data sekali saja
df = pd.read_csv("kz.csv")

def recommend_products(user_id, top_n=5):
    # pastikan user ada
    if user_id not in df['user_id'].values:
        return []

    # produk yang sudah dibeli user
    user_products = df[df['user_id'] == user_id]['product_id'].unique()

    # produk populer (selain yang sudah dibeli user)
    recommendations = (
        df[~df['product_id'].isin(user_products)]
        .groupby('product_id')
        .size()
        .sort_values(ascending=False)
        .head(top_n)
        .index
        .tolist()
    )

    return recommendations
