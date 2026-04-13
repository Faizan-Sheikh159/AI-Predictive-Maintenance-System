from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.feature_engineering import feature_engineering
from src.model import split_and_train
from src.evaluate import evaluate_model
from src.predict import save_predictions
from src.visualize import plot_confusion_matrix, plot_feature_importance
from src.visualize import plot_feature_importance

df = load_data("data/sensor_data.csv")
df = feature_engineering(df)
X, y = preprocess_data(df)

model, X_train, X_test, y_train, y_test = split_and_train(X, y)
y_pred = evaluate_model(model, X_test, y_test)
save_predictions(y_test, y_pred)

plot_confusion_matrix(y_test, y_pred)
plot_feature_importance(model, X.columns)
plot_feature_importance(model, X.columns)