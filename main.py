while True:

        # Nhập dữ liệu đầu vào 
        quantity = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
        
        # Kiểm tra điều kiện lỗi: Số âm hoặc bằng 0
        if quantity <= 0:
            print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
            continue  # Quay lại đầu vòng lặp để yêu cầu nhập lại
            
        # Điều kiện đúng: Số dương > 0
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {quantity} nhân sự mới!")
        break  # Dừng vòng lặp và thoát ra ngoài
        
print("---- CHƯƠNG TRÌNH KẾT THÚC ----");