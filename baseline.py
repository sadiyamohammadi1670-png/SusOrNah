import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.pipeline import make_pipeline

train, test = pd.read_csv("train.csv"), pd.read_csv("test.csv")
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), max_features=100000),
    LogisticRegression(max_iter=1000, class_weight="balanced"),
)
model.fit(train.text, train.label)
print(classification_report(test.label, model.predict(test.text)))
joblib.dump(model, "baseline.joblib")
