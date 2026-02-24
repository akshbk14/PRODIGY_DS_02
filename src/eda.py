import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")


def survival_count(df):
    plt.figure()
    sns.countplot(x='Survived', data=df)
    plt.title("Survival Count")
    plt.savefig("outputs/survival_count.png")
    plt.show()


def survival_by_gender(df):
    plt.figure()
    sns.countplot(x='Sex', hue='Survived', data=df)
    plt.title("Survival by Gender")
    plt.savefig("outputs/survival_by_gender.png")
    plt.show()


def survival_by_class(df):
    plt.figure()
    sns.countplot(x='Pclass', hue='Survived', data=df)
    plt.title("Survival by Passenger Class")
    plt.savefig("outputs/survival_by_class.png")
    plt.show()


def age_distribution(df):
    plt.figure()
    plt.hist(df['Age'], bins=30)
    plt.title("Age Distribution")
    plt.savefig("outputs/age_distribution.png")
    plt.show()


def correlation_heatmap(df):
    plt.figure(figsize=(10,6))
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.savefig("outputs/correlation_heatmap.png")
    plt.show()