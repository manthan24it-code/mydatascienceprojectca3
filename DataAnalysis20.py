# ============================================================================
# MAHATMA EDUCATION SOCIETY'S PILLAI COLLEGE OF ARTS COMMERCE & SCIENCE
# CA 2 PROJECT ON "ecommerce Dataset Analysis 20 "
# SEMESTER 4 - 2026-27
# ============================================================================

#  1) print all dataset
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
print(df.head(3501))
#=========================================================================

#2)dataset information
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
#dataset information
print("\nDataset information:")
print(df.info())
#========================================================================

#3) summary
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
#statistical summary
print("\nStatistical description:")
print(df.describe())
#========================================================================


#==========================================================================
# A) Data Cleaning Technique
#1) Handling missing values
#==========================================================================
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
print("\nMissing values in each column:")
print(df.isnull().sum())

#===========================================================================
#1.1 Finding the mean 
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
df_mean = df.fillna(df.mean(numeric_only=True))
print("Finding mean")
print(df_mean)
#===========================================================================
#1.2 Finding the median
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
df_median = df.fillna(df.median(numeric_only=True))
print("finding the median")
print(df_median)
#=============================================================================
#1.3 drop
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
print("drop")
df_drop = df.dropna()
print(df_drop)
#==============================================================================


#=============================================================================
#2) handling Duplicate record
#===========================================================================
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
print("\nDuplicate records count:")
print(df.duplicated().sum())
#===========================================================================


#===========================================================================
#3) Detecting & Handling Outliers
#============================================================================
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("ecommerce.csv")

# Select numeric columns
numeric_cols = df.select_dtypes(include=np.number).columns

# Remove outliers using IQR
for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df = df[(df[col] >= lower) & (df[col] <= upper)]


print(df)
#===============================================================================


#===============================================================================
#4) Handling Enconsistent data
#===============================================================================
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("ecommerce.csv")
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip().str.lower()
print("\nInconsistent text data cleaned")
print(df)
#===============================================================================


#================================================================================
#5) Renaming the column
#===============================================================================
#Old columns:
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
print("\nOld column names:")
print(df.columns)

#===========================================
#Rename columns
#===========================================
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
df = df.rename(columns={
    df.columns[0]: "customer_id",
    df.columns[1]: "product_name",
    df.columns[6]: "how_much_profit"})
print("\nNew column names:")
print(df.columns)
#===================================================================================


#===================================================================================
# B)Data Transformation Technique
#6) Data type Conversion
#Datatype  conversion
#===================================================================================
import pandas as pd
import numpy as np
df = pd.read_csv("ecommerce.csv", encoding="latin1")
df['Quantity'] = df['Quantity'].astype(int)
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Sales'] = df['Sales'].astype(float)

print("\nAfter conversion:")
print(df.dtypes)
#====================================================================================


#=====================================================================================
#7) Scaling data
#====================================================================================
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv")
numeric_cols = df.select_dtypes(include=np.number)

df_minmax = df.copy()
for col in numeric_cols.columns:
    min_val = df[col].min()
    max_val = df[col].max()
    df_minmax[col] = (df[col] - min_val) / (max_val - min_val)

print("Min-Max Scaled Data:")
print(df_minmax.head(3501))
#======================================================================================


#=======================================================================================
#8) Normalization
#=======================================================================================
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("ecommerce.csv")
numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
df_normalized = df.copy()
for col in numeric_cols:
    min_val = df[col].min()
    max_val = df[col].max()
    df_normalized[col] = (df[col] - min_val) / (max_val - min_val)

print("Normalized Data:")
print(df_normalized.head(3501))
#==========================================================================================


#===========================================================================================
#9) Binning
#===========================================================================================
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("ecommerce.csv")
# Handle missing values first
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].mean())

df['Quantity_Bin_Width'] = pd.cut(
    df['Quantity'],
    bins=4,
    labels=['Low', 'Medium', 'High', 'Very High']
)

print("Equal-Width Binning:")
print(df[['Quantity', 'Quantity_Bin_Width']].head(3501))

df['Quantity_Bin_Freq'] = pd.qcut(
    df['Quantity'],
    q=4,
    labels=['Low', 'Medium', 'High', 'Very High']
)

print("\nEqual-Frequency Binning:")
print(df[['Quantity', 'Quantity_Bin_Freq']].head(3501))

print("\nEqual-Width Bin Counts:")
print(df['Quantity_Bin_Width'].value_counts(3501))

print("\nEqual-Frequency Bin Counts:")
print(df['Quantity_Bin_Freq'].value_counts(3501))
#===============================================================================================


#===============================================================================================
#10) Aggreaction
#==============================================================================================
import pandas as pd
import numpy as np

df = pd.read_csv("ecommerce.csv", encoding="latin1")
#Select numerical columns
numeric_cols = df.select_dtypes(include=np.number)
#Aggregation on ALL numerical columns
aggregation_result = numeric_cols.agg(['min', 'max', 'count'])

print("Aggregation Result (Min, Max, Count):")
print(aggregation_result)
#Aggregation on a SPECIFIC column (Example: Quantity)
quantity_agg = df['Quantity'].agg(['min', 'max', 'count'])

print("\nQuantity Aggregation:")
print(quantity_agg)
#=================================================================================================


#=================================================================================================
# C)Explanatory data analysis
#11) EDA
#=================================================================================================
import pandas as pd
import numpy as np
df = pd.read_csv("ecommerce.csv", encoding="latin1")
# Select numerical columns
numeric_cols = df.select_dtypes(include=np.number)
#Mean
mean_values = numeric_cols.mean()
print("Mean of numerical columns:")
print(mean_values)
#Median
median_values = numeric_cols.median()
print("\nMedian of numerical columns:")
print(median_values)
#Mode
mode_values = numeric_cols.mode()
print("\nMode of numerical columns:")
print(mode_values)
#======================================================================================================


#========================================================================================================
#12) graphs 
#Histogram
#=======================================================================================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("ecommerce.csv", encoding="latin1")
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())

plt.hist(df['Sales'], bins=10)
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.title("Histogram of Sales")
plt.show()
#========================================================================================================

#========================================================================================================
#Bar chart
#=====================================================================================
import pandas as pd
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")

# Count records per region
country_count = df['Region'].value_counts().head(10)  # top 10 regions

# Plot bar chart
plt.bar(country_count.index, country_count.values)
plt.xlabel("Region")
plt.ylabel("Number of Orders")
plt.title("Top 10 Regions by Number of Orders")
plt.xticks(rotation=45)
plt.show()
#========================================================================================================

#========================================================================================================
#Box plot
#=====================================================================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")

# Convert Sales and Profit to numeric & handle missing values
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')

df['Sales'] = df['Sales'].fillna(df['Sales'].mean())
df['Profit'] = df['Profit'].fillna(df['Profit'].mean())

# Create box plot
plt.boxplot([df['Sales'], df['Profit']], tick_labels=['Sales', 'Profit'])
plt.xlabel("Variables")
plt.ylabel("Values")
plt.title("Box Plot of Sales and Profit")
plt.show()
#==========================================================================================================

#==========================================================================================================
#Scatter Plot
#=======================================================================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')

df['Quantity'] = df['Quantity'].fillna(df['Quantity'].mean())
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())

plt.scatter(df['Quantity'], df['Sales'])
plt.xlabel("Quantity")
plt.ylabel("Sales")
plt.title("Scatter Plot of Quantity vs Sales")
plt.show()
#===========================================================================================================


#==========================================================================================================
#D)Feature Engineering 
#13) One Hot Encoding
#===========================================================================================================
import pandas as pd
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")
# Find categorical columns automatically
cat_cols = df.select_dtypes(include='object').columns

print("Categorical Columns:")
print(cat_cols)

# Apply One-Hot Encoding
df_encoded = pd.get_dummies(df, columns=cat_cols)
# Display result
print("\nDataset after One-Hot Encoding:")
print(df_encoded.head())
#============================================================================================================


#===========================================================================================================
#14) Dummy variable creation
#============================================================================================================
import pandas as pd
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")
# Find categorical columns
cat_cols = df.select_dtypes(include='object').columns

print("Categorical Columns:")
print(cat_cols)
df_dummy = pd.get_dummies(df, columns=cat_cols, drop_first=True)
print("\nDataset after Dummy Variable Creation:")
print(df_dummy.head())
#==============================================================================================================


#==============================================================================================================
#15) Label Encoding
#============================================================================================================
import pandas as pd
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")
for col in df.columns:
    df[col] = df[col].astype(str).astype('category').cat.codes

print("Dataset after Label Encoding:")
print(df.head())
#=============================================================================================================


#=============================================================================================================
#16) Feature Extraction
#============================================================================================================
import pandas as pd
# Load dataset
df = pd.read_csv("ecommerce.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce', dayfirst=True)
# Extract Year, Month, Day from Order Date
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Day'] = df['Order Date'].dt.day

# Convert Quantity and Sales to numeric
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Quantity'] = df['Quantity'].fillna(0)
df['Sales'] = df['Sales'].fillna(0)
df['TotalAmount'] = df['Quantity'] * df['Sales']

print("Dataset after Feature Extraction:")
print(df[['Order Date', 'Year', 'Month', 'Day', 'Quantity', 'Sales', 'TotalAmount']].head(3501))
#=============================================================================================================


#=============================================================================================================
#17) Feature Scaling
#=============================================================================================================
import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")
num_cols = df.select_dtypes(include=np.number).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
# Apply Min-Max Feature Scaling
df_scaled = df.copy()

for col in num_cols:
    df_scaled[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

print("Dataset after Feature Scaling:")
print(df_scaled.head(3501))
#===========================================================================================================


#===========================================================================================================
#18) Dimensionality reduction
#===========================================================================================================
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")

# Select numerical columns
num_df = df.select_dtypes(include=np.number)

# Fill missing values
num_df = num_df.fillna(num_df.mean())
X = (num_df - num_df.mean()) / num_df.std()

cov_matrix = np.cov(X.T)
eigen_values, eigen_vectors = np.linalg.eig(cov_matrix)
idx = np.argsort(eigen_values)[::-1]
eigenvectors = eigen_vectors[:, idx]
principal_components = eigen_vectors[:, :2]
X_reduced = np.dot(X, principal_components)
df_reduced = pd.DataFrame(X_reduced, columns=['PC1', 'PC2'])
print("Reduced Dataset (2 Dimensions):")
print(df_reduced.head(3501))
#=================================================================================================================


#=================================================================================================================
#E) Text data processing techniques
# 19) Lower casing
#==================================================================================================================
import pandas as pd
# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")
# Select all text columns
text_cols = df.select_dtypes(include='object').columns
# Apply lower casing to all text columns
for col in text_cols:
    df[col] = df[col].astype(str).str.lower()
print("Dataset after Lower Casing:")
print(df[text_cols].head(3501))
#=================================================================================================================


#==================================================================================================================
#20) Remove Punctuation
#===================================================================================================================
import pandas as pd
import string

# Load dataset
df = pd.read_csv("ecommerce.csv", encoding="latin1")

# Select text columns
text_cols = df.select_dtypes(include='object').columns

# Remove punctuation
for col in text_cols:
    df[col] = df[col].astype(str).apply(
        lambda x: x.translate(str.maketrans('', '', string.punctuation))
    )

print("Dataset after Removing Punctuation:")
print(df[text_cols].head(3501))
#==================================================================================================================
#===========================================Data Analysis all 20 ===================================================




























