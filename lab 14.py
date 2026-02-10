import pandas as pd

df = pd.read_csv("day14_users_raw.csv")
import pandas as pd
import numpy as np

def clean_types(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="ignore")
        if df[col].dtype == object:
            try:
                df[col] = pd.to_datetime(df[col], errors="raise")
            except Exception:
                pass
    return df


def clean_missing(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mode().iloc[0])
        else:
            df[col] = df[col].fillna(df[col].mode().iloc[0])
    return df


def handle_outliers(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        df[col] = df[col].clip(lower, upper)
    return df


def clean_strings_and_dates(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = (
                df[col]
                .astype(str)
                .str.strip()
                .str.lower()
                .replace("nan", np.nan)
            )
    return df


def validate_cleaned(df: pd.DataFrame) -> None:
    if df.isnull().any().any():
        raise ValueError("Validation failed: Missing values remain.")
    if df.empty:
        raise ValueError("Validation failed: DataFrame is empty.")
    if df.duplicated().any():
        raise ValueError("Validation failed: Duplicate rows detected.")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = clean_types(df)
    df = clean_strings_and_dates(df)
    df = clean_missing(df)
    df = handle_outliers(df)
    validate_cleaned(df)
    return df


# ---- Run end-to-end ----
if __name__ == "__main__":
    cleaned_df = clean_data(df)

    print("Cleaned Data Preview:")
    print(cleaned_df.head())

    print("\nCleaned Data Info:")
    print(cleaned_df.info())

