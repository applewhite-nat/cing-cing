a = float(input("Masukkan angka pertama: "))
b = float(input("Masukkan angka kedua: "))
op = input("Pilih operator (+,-,*,/): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b != 0:
        print(a / b)
    else:
        print("Tidak bisa dibagi nol")
else:
    print("Operator salah")