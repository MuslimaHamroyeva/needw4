def bmi(weight_kg, height_m):
    bmi_value = weight_kg / height_m ** 2
    r = round(bmi_value, 1)
    if r < 18.5:
        category = "Underweight"
    elif r < 25:
        category = "Normal weight"
    elif r < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return r, category
value, category = bmi(70, 1.75)
print(value, category)
