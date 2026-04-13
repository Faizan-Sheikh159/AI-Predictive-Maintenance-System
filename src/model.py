from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def split_and_train(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        random_state=42,
        class_weight="balanced",
        n_estimators=200,
        max_depth=10
    )
    model.fit(X_train, y_train)

    return model, X_train, X_test, y_train, y_test