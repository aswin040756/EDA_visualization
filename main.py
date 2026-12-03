
from src.data_loader import load_data
from src.data_analysis import analyze_data
from src.visualization import create_visualizations

print("================================")
print(" IRIS DATASET - EDA PROJECT")
print("================================")

# Step 1: Load dataset
df = load_data()

# Step 2: Perform data analysis
analyze_data(df)

# Step 3: Create visualizations
create_visualizations(df)

print("\n================================")
print(" EDA PROJECT COMPLETED SUCCESSFULLY")
print("================================")
