def distance(x1, y1, x2, y2):
    distance = ((x2 - x1)**2 + (y2 - y1) ** 2) ** (1 / 2)
    result = round(distance, 2)
    return result
print(distance(0, 0, 3.855, 4.963))
