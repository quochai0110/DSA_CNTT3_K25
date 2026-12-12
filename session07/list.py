a = 1
print(f"địa chỉ của biến a là : {id(a)}")

b = 20 
print(f"địa chỉ của biến b là : {id(b)}")

students = ["ngọc", "nam","phúc"]
# thêm phần tử vào mảng
students.append("hoàng")
print("danh sách lớp sau khi thêm:",students)
""" 
KHI KHAI 1 MẢNG 
    1: SIZE : SỐ LƯỢNG PHẦN TỬ CÓ TRONG MẢNG
    2. CAPACITY: SỨC CHỨA 
"""
""" 
    CÁC THAO TÁC LÀM VIỆC VỚI MẢNG
    1. THÊM PHẦN TỬ VÀO TRONG MẢNG
        + THÊM VÀO CUỐI : KIỂM TRA SIZE < CAPACITY THÌ THÊM VÀO O(1)
                        + SIZE >= CAPACITY  THÌ SAO CHÉP MẢNG BAN ĐẦU ĐƯA SANG VÙNG
                        NHỚ MỚI LỚN HƠN VÙNG NHỚ BAN ĐẦU (GẤP ĐÔI)
        + THÊM VÀO ĐẦU  : SIZE VÀ CAPACITY 
                        PHẢI DỊCH CÁC PHẦN TỬ SANG PHẢI O(N)
        + THÊM VÀO VỊ TRÍ BẤT KÌ 
                        PHẢI DỊCH CÁC PHẦN TỪ SANG PHẢI TỪ VỊ TRÍ K O(N) - K 
    2. XÓA PHẦN TỬ  POP()
        + XÓA Ở ĐẦU : DỊCH CÁC PHẦN TỬ SANG TRÁI  . O(N)
        + XÓA Ở CUỐI : 0(1)
        + XÓA Ở VỊ TRÍ BẤT KÌ : PHẢI DỊCH CÁC PHẦN TỬ SAU VỊ TRÍ K SANG TRÁI O(N) - K
    3. CẬP NHẬT   O(1)
    4. SẮP XẾP   TÙY VÀO THUẬT TOÁN MÌNH CHỌN 
    5. TÌM KIẾM : 
        + TUYẾN TÍNH : 0(N)
        + TÌM KIẾM NHỊ PHÂN : O(LOGN) (MẢNG PHẢI SẮP XẾP)
    6. LỌC PHẦN TỬ  O(N)
    7. THAM CHIẾU (REFERENCE) VÀ THAM TRỊ (PRIMITIVE)
"""