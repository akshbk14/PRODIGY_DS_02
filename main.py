from src.data_loader import load_data, basic_info
from src.data_cleaning import clean_data, save_clean_data
from src.eda import (
    survival_count,
    survival_by_gender,
    survival_by_class,
    age_distribution,
    correlation_heatmap
)


def main():

    # Load data
    df = load_data("data/train.csv")

    # Show basic info
    basic_info(df)

    # Clean data
    df = clean_data(df)

    # Save cleaned data
    save_clean_data(df, "data/cleaned_titanic.csv")

    # Perform EDA
    survival_count(df)
    survival_by_gender(df)
    survival_by_class(df)
    age_distribution(df)
    correlation_heatmap(df)


if __name__ == "__main__":
    main()