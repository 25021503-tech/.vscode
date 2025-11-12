def calculate_electricity_bill(ten_chu_ho, chi_so_thang_truoc, chi_so_thang_nay):
    consumption = chi_so_thang_nay - chi_so_thang_truoc
    prices = [1984, 2050, 2380, 2998, 3350, 3460]
    limits = [50, 100, 200, 300, 400]
    
    bill_amount = 0
    remaining_consumption = consumption
    for i in range(len(limits)):
        if remaining_consumption <= 0:
            break
        if i == 0:
            tier_amount = min(remaining_consumption, limits[i])
        else:
            tier_amount = min(remaining_consumption, limits[i] - limits[i-1])
            
        bill_amount += tier_amount * prices[i]
        remaining_consumption -= tier_amount
    if remaining_consumption > 0:
        bill_amount += remaining_consumption * prices[5]
    total_bill = bill_amount *1.08
    
    print(f"Họ và tên: {ten_chu_ho}")
    print("Tiền phải trả là: ", int(total_bill))
    return total_bill


calculate_electricity_bill("Pham Xuan Toai", 1020, 1070)

calculate_electricity_bill("Nguyen Xuan Long", 2097,2278 )

calculate_electricity_bill("Nguyen Xuan Hai", 2000, 2586)
