n = input("Nhập một kí tự: ")
if n.isalpha():
    print(f"{n} là chữ cái")
elif n.isalnum():
    print(f"{n} là chữ số")
else :
    print(f"{n} k phải chữ k phải số")