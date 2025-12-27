from sklearn import tree

#[height, weight, shoe size]
X = [[181, 80, 44], [177, 70, 43], [160, 60, 38], [154, 54, 37],
     [166, 65, 40], [190, 90, 47], [175, 64, 39], [177, 70, 40], [159, 55, 37],
     [171, 75, 42], [181, 85, 43]]

Y = ['male', 'female', 'female', 'female', 'male', 'male',
    'male',  'female', 'male', 'female', 'male']

clf = tree.DecisionTreeClassifier()

clf = clf.fit(X, Y)

height = input("Enter your height in cm: ")
weight = input("Enter your weight in kg: ")
shoe_size = input("Enter your shoe size in eu: ")

prediction = clf.predict([[height, weight, shoe_size]])

print(prediction)