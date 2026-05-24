sodon = int(input("nhập số đơn hàng : "))

for i in range(1, sodon + 1):
    giatri = int(input(f"nhập giá trị đơn hàng số {i} :"))

    max = giatri
    min = giatri

    if giatri > max:
        max = giatri
    if giatri < min:
        min = giatri

print(f"giá trị đơn hàng lớn nhất là : {max}")
print(f"giá trị đơn hàng nhỏ nhất là : {min}")
