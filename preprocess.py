#===========================
#3 ÖN İŞLEME
#===========================
import df

df["MonthlyIncome"].fillna(df["MonthlyIncome"].median(), inplace=True)
#Sayılsal ve kategorik değişkenleri tanır
num_features = ["Age","MonthlyIncome","TenureMonths","NumProducts"]
cat_features = ["Gender","HasCrCard","IsActiveMember"]
#Ön işleme pipeline
numeric_transformer = Pipeline(steps=[("scaler", StandardScaler())])
categorical_transformer = Pipeline(steps=[("onehot", OneHotEncoder(drop="first"))])
preprocessor = ColumnTransformer(
    ("num",numeric_transformer, num_features),
    ("cat",categorical_transformer,cat_features)
)