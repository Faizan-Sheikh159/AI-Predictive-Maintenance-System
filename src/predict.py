import pandas as pd

def save_predictions(y_test, y_pred):
    results = pd.DataFrame({
        'actual': y_test.values,
        'prediction': y_pred
    })
    results.to_csv("outputs/predictions.csv", index=False)
    print("Predictions saved to outputs/predictions.csv")