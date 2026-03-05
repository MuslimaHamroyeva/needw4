def summarise(a, b, c, d, e):
    print(f'Minimum : {min(a, b, c, d, e)}')
    print(f'Maximum : {max(a, b, c, d, e)}')
    print(f'Sum : {(a + b + c + d + e)}')
    print(f'Number of Even Numbers :  {(a % 2 == 0) + (b % 2 == 0) + (c % 2 == 0) + (d % 2 == 0) + (e % 2 == 0)} ')
    print(f'Number of Odd Numbers :  {(a % 2 != 0) + (b % 2 != 0) + (c % 2 != 0) + (d % 2 != 0) + (e % 2 != 0)} ')
summarise(8, 9, 23, 45, 1)

