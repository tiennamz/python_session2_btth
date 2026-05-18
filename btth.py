name = input("Nhập tên bệnh nhân: ")
year_of_date = int(input("Năm sinh: "))
number_of_sick_days = int(input("Số ngày bị bệnh: "))
temperature = float(input("Nhiệt độ: "))
price = float(input("Chi phí khám: "))


if name == "":
    print("Tên đang trống")
elif year_of_date < 1900 and year_of_date > 2026:
    print("Năm sinh không hợp lệ")
elif number_of_sick_days < 0:
    print("Số ngày bệnh không hợp lệ")
elif temperature < 30 or temperature > 45:
    print("Nhiệt độ không hợp lệ")
elif price < 0:
    print("Viện phí không hợp lệ")
else:
    age = 2026 - year_of_date
    total_price = price * 1.1
    status_health = ""
    prioritize_level = ""
    
    if  temperature > 38 and number_of_sick_days > 3:
        status_health = "Nguy hiểm"
        if age > 60:
            prioritize_level = "Cấp cứu"
        else:
            prioritize_level = "Ưu tiên cao"
    elif temperature > 38:
        status_health = "Sốt cao"
        prioritize_level = "Bình thường"
    elif temperature > 37.5: 
        status_health = "Sốt nhẹ"
        prioritize_level = "Bình thường"
    else:
        status_health = "bình thường"
        prioritize_level = "Bình thường"
        
    evaluate_price = "Cao" if total_price > 500000 else "Thấp"
    
print("--- Kết quả ---")
print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"Nhiệt độ: {temperature}°C ")
print(f"Số ngày bệnh: {number_of_sick_days}")
print("\n")
print(f"Tình trạng: {status_health}")
print(f"Mức độ ưu tiên: {prioritize_level}")
print("\n") 
print(f"Tổng mức chi phí: {total_price} VNĐ")
print(f"Mức chi phí: {evaluate_price}")












