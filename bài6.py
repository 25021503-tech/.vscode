a = float(input("Nhập cạnh a:"))
b = float(input("Nhập cạnh b:"))
c = float(input("Nhập cạnh c:"))
if (a+b>c) and (a+c>b) and (c+b>a) :
    p = (a+b+c)/2
    s2 = ((p*(p-a)*(p-b)*(p-c)))**0.5
    print("Diện tích tam giác là:" , round(s2,1))
else :
    print("Không phải 3 cạnh tam giác.")