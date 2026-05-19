# phân tích in output 
# input em sẽ dùng input để để nhập 3 dữ liệu tuổi huyết áp và đường huyết cả 3 dữ liệu em gán int số nguyên
# output nếu đủ điều kiện thì cho phép phẫu thuật và nếu không đạt bất kỳ tiêu chí nào thì từ chối phẫu thuật còn nếu dữ liệu âm hoặc vô lý thì báo lỗi
# đề xuất giải pháp
# giải pháp 1 gộp điều kiện flat logic em thấy khi dùng cách này code sẽ ngắn gọn và sạch dễ viết hơn phù hợp với các bài toán nhỏ nhỏ
# if age < 75 and 90 <= systolic_bp <= 140 and blood_sugar < 150:
# đối với giải pháp này khi dùng vào bài trên sẽ có những nhược điểm sẽ khó biết bệnh nhân sẽ bị sai ở điều kiện nào chỉ có thể thôgn báo chung chung
# giải pháp 2 điều kiện lồng nhau nested if đối với cách này sẽ thấy rõ được bệnh nhân bị lỗi ở dâu và thông báo rõ lỗi sai phù hợp với bài toán hơn
# if age < 75:
    #if 90 <= systolic_bp <= 140:
    #if blood_sugar < 150:
# em thấy nhược điểm là code sẽ dài hơn và phải thụt đầu dòng cvho đúng
# en sẽ chọn cách 2 để áp dụng vào bài
# in tiêu đề hệ thống sàng lọc tiền phẫu thuật
age = int(input("Enter patient's age: "))
systolic_bp = int(input("Enter systolic blood pressure: "))
blood_sugar = int(input("Enter blood sugar level: "))
# kiểm tra âm 
if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("lỗi không được âm")
# kiểm tra tuổi dưới 75
elif age >= 75:
    print('Phải dưới 75 tuổi')
# kiểm tra huyết áp phải từ 90 đến 140
elif systolic_bp < 90 or systolic_bp > 140:
    print("Phải nằm trong giới hạn an toàn từ 90 đến 140 mmHg")
# kiểm tra đường huyết phải dưới 150
elif blood_sugar >= 150:
    print("Phải dưới 150 mg/dL")
# nếu đủng thì đủ điều kiện phẫu thuật
else:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")