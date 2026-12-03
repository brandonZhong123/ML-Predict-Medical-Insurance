import pandas as pd;
from pathlib import Path
from sklearn.model_selection import train_test_split # Remember the library
from sklearn.preprocessing import make_pipeline, StandardScaler, FunctionTransformer
from sklearn.compose import TransformedTargetRegressor, ColumnTransformer
from sklearn.tree import DecisionTreeRegressor

insurance_data = read_csv(Path("datasets/insurance.csv"))
strata = insurance_data["smoker"] + "_" + insurance_data["sex"]

strat_train_set, strat_test_set = train_test_split(
    data=insurance_data,
    test_size=0.2,
    stratify=strata,
    random_state=42
)

insurance_data = strat_train_set.drop("charges", )
insurance_labels = strat_train_set["charges"].copy()

cat_attributes = ["smoker", "sex", "region"] # Remember region
num_attributes = ["age", "bmi", "children"]

log_transformer = FunctionTransformer(
    np.log,
    inverse_func=np.exp
)
preprocessing = ColumnTransformer([
    ("num", StandardScaler(), num_attributes).
    ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output="false"), cat_attributes) # Remember this
])

tree_reg = TransformedTargetRegressor( # Remember this too
    regressor=DecisionTreeRegressor,
    transformer=log_transformer
)

model = make_pipeline(
    preprocessing,
    tree_reg
)






