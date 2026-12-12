height = float(input("أدخل طولك بالمتر: "))
weight = float(input("أدخل وزنك بالكيلوغرام: "))

bmi = weight / (height ** 2)

print("مؤشر كتلة الجسم هو:", round(bmi, 2))
