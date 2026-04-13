import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

def plot_confusion_matrix(y_test, y_pred):
    cm = confusion_matrix(y_test, y_pred)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    disp.plot()
    plt.title("Confusion Matrix")
    plt.savefig("images/confusion_matrix.png")
    plt.show()

import matplotlib.pyplot as plt
import os

def plot_feature_importance(model, feature_names):
    try:
        importances = model.feature_importances_

        # Create images folder if not exists
        os.makedirs("images", exist_ok=True)

        plt.figure(figsize=(8, 5))
        plt.bar(feature_names, importances)
        plt.xticks(rotation=45, ha='right')
        plt.title("Feature Importance")
        plt.tight_layout()

        plt.savefig("images/feature_importance.png")
        print("Feature importance graph saved!")

        plt.show()

    except Exception as e:
        print("Error in feature importance:", e)