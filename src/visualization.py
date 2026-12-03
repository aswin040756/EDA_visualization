
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def create_visualizations(df):

    output_folder = Path("outputs/charts")
    output_folder.mkdir(parents=True, exist_ok=True)

    # 1. Line Chart
    plt.figure(figsize=(8, 5))

    plt.plot(df.index, df["sepal length (cm)"])

    plt.title("Sepal Length Distribution")
    plt.xlabel("Index")
    plt.ylabel("Sepal Length")

    plt.savefig(output_folder / "line_chart.png")
    plt.show()
    plt.close()

    print("Insight: Sepal length varies across Iris samples.")

    # 2. Bar Chart
    plt.figure(figsize=(8, 5))

    df["species"].value_counts().plot(kind="bar")

    plt.title("Species Count")
    plt.xlabel("Species")
    plt.ylabel("Count")

    plt.savefig(output_folder / "bar_chart.png")
    plt.show()
    plt.close()

    print("Insight: All three species have equal sample counts.")

    # 3. Histogram
    plt.figure(figsize=(8, 5))

    plt.hist(df["petal length (cm)"], bins=15)

    plt.title("Petal Length Distribution")
    plt.xlabel("Petal Length")
    plt.ylabel("Frequency")

    plt.savefig(output_folder / "histogram.png")
    plt.show()
    plt.close()

    print("Insight: Petal lengths show different value concentrations.")

    # 4. Scatter Plot
    plt.figure(figsize=(8, 5))

    sns.scatterplot(
        data=df,
        x="sepal length (cm)",
        y="petal length (cm)",
        hue="species"
    )

    plt.title("Sepal Length vs Petal Length")

    plt.savefig(output_folder / "scatter_plot.png")
    plt.show()
    plt.close()

    print("Insight: Different species form distinguishable clusters.")

    # 5. Boxplot
    plt.figure(figsize=(9, 5))

    sns.boxplot(data=df.drop(columns=["species"]))

    plt.title("Feature Outlier Detection")
    plt.xticks(rotation=20)

    plt.savefig(output_folder / "boxplot.png")
    plt.show()
    plt.close()

    print("Insight: Boxplots help identify potential outliers.")

    # 6. Correlation Heatmap
    plt.figure(figsize=(8, 5))

    sns.heatmap(
        df.drop(columns=["species"]).corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")

    plt.savefig(output_folder / "heatmap.png")
    plt.show()
    plt.close()

    print("Insight: Petal length and petal width are strongly correlated.")

    # 7. Pairplot
    pair_plot = sns.pairplot(df, hue="species")

    pair_plot.savefig(output_folder / "pairplot.png")
    plt.show()
    plt.close("all")

    print("Insight: Pairplot helps compare relationships between all features.")

    print("\nAll visualizations saved successfully!")
