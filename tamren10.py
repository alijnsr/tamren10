import numpy as np
num = int(input("چند حساب بانکی می‌خواهید ایجاد کنید"))

names = []
balances = []

for i in range(num):
    name = input(f"نام صاحب حساب {i+1}: ")
    bal = float(input("موجودی اولیه "))
    names.append(name)
    balances.append(bal)
balances = np.array(balances)
while True:
    print("\n===== منوی عملیات بانکی =====")
    print("1. نمایش موجودی همه حساب‌ها")
    print("2. سپرده‌گذاری")
    print("3. برداشت")
    print("4. نمایش حساب‌های با موجودی بالاتر از میانگین")
    print("5. خروج")
 
    choice = input("یک گزینه را انتخاب کنید: ")
    if choice == "1":
        print("\n--- موجودی همه حساب‌ها ---")
        for n, b in zip(names, balances):
            print(f"{n}: {b}")
    elif choice == "2":
        target = input("نام حساب برای سپرده‌گذاری: ")
        if target in names:
            idx = names.index(target)
            amount = float(input("مبلغ سپرده: "))
            balances[idx] += amount
            print("سپرده انجام شد.")
        else:
            print("چنین حسابی وجود ندارد.")

    elif choice == "3":
        target = input("نام حساب برای برداشت: ")
        if target in names:
            idx = names.index(target)
            amount = float(input("مبلغ برداشت: "))
            if amount <= balances[idx]:
                balances[idx] -= amount
                print("برداشت انجام شد.")
            else:
                print("موجودی کافی نیست.")
        else:
            print("چنین حسابی وجود ندارد.")


    elif choice == "4":
        avg = np.mean(balances)
        print(f"\nمیانگین موجودی حساب‌ها: {avg}")
        print("--- حساب‌های بالاتر از میانگین ---")
        for n, b in zip(names, balances):
            if b > avg:
                print(f"{n}: {b}")

    elif choice == "5":
        print("برنامه پایان یافت")
        break

    else:
        print("گزینه نامعتبر")
