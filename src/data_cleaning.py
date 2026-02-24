import pandas as pd


def clean_data(df):
    """
    Perform data cleaning
    """

    # Fill missing Age with median
    df['Age'].fillna(df['Age'].median(), inplace=True)

    # Fill missing Embarked with mode
    df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

    # Drop Cabin (too many missing values)
    df.drop(columns=['Cabin'], inplace=True)

    # Convert categorical to numeric
    df['Sex'] = df['Sex'].map({
        'male': 0,
        'female': 1
    })

    df['Embarked'] = df['Embarked'].map({
        'S': 0,
        'C': 1,
        'Q': 2
    })

    return df


def save_clean_data(df, path):
    df.to_csv(path, index=False)