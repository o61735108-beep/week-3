import pandas as pd
dfs = pd.read_csv("day15_real_dataset_large.csv")

def clean_data_project(df_raw):
    df = df_raw.copy()

    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["income"] = pd.to_numeric(df["income"], errors="coerce")
    df["signup_time"] = pd.to_datetime(df["signup_time"], errors="coerce")
    # Missing
    df["age_missing"] = df["age"].isna().astype(int)
    df["age"] = df["age"].fillna(df["age"].median())
    df["income_missing"] = df["income"].isna().astype(int)
    df["income"] = df["income"].fillna(df["income"].median())
    # Outliers
    df["income"] = df["income"].clip(upper=df["income"].quantile(0.99))
    # Strings and dates
    df["city"] = df["city"].str.strip().str.lower()
    df["signup_time"] = df["signup_time"].dt.tz_localize("UTC")
    return df

df_clean = clean_data_project(dfs)
print(df_clean.info())
print(df_clean[["age", "income"]].describe())
print(df_clean["city"].value_counts().head())
print(df_clean["signup_time"].dt.tz)




cleaning_decisions = {
    "age": "i convert age to integer and removed the nulls by filling them to integers",
    "income": "i converted the income column to integer and removed the nulls by filling them to integers",
    "sign_time": "i converted the sign_time column to datetime which is UTC and removed the nulls by filling them to integers",
    "city": "i converted city to string and removed the nulls by filling them to strings",

}


print(clean_data_project(dfs))