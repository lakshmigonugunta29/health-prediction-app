from sklearn.tree import DecisionTreeClassifier

X = [
    [90,14,180],
    [95,15,170],
    [160,12,250],
    [170,11,260],
    [130,10,190],
    [125,9,185]
]

y = [
    "Healthy",
    "Healthy",
    "Diabetes Risk",
    "Diabetes Risk",
    "Anemia Risk",
    "Anemia Risk"
]

model = DecisionTreeClassifier()
model.fit(X,y)