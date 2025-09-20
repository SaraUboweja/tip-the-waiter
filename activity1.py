def total_calc(bill_amount,tip_perc):
    total=bill_amount*(tip_perc/100)
    total=round(total,2)
    print(f"please pay ${total}")
total_calc(150,20)