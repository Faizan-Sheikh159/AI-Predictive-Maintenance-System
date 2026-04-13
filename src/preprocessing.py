def preprocess_data(df):
    df = df.dropna()

    X = df[
        [
            'Air temperature [K]',
            'Process temperature [K]',
            'Rotational speed [rpm]',
            'Torque [Nm]',
            'Tool wear [min]'
        ]
    ]

    y = df['Machine failure']

    return X, y
