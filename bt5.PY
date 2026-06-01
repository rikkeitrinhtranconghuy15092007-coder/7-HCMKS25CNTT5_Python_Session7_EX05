raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

products = []

def chuan_hoa_va_giai_ma():
    global products
    products.clear()
    
    items = raw_batch.strip().split(" ; ")
    
    for item in items:
        code = item.strip().upper()
        if not code:
            continue
            
        parts = code.split("-")
        if len(parts) != 4:
            continue
            
        prod_type = parts[0]
        country = parts[1]
        year = parts[2]
        serial = parts[3]
        
        if len(year) == 2:
            year = "20" + year
        
        if serial.isdigit():
            status = "Pass"
        else:
            status = "Lỗi Serial - Reject"
        
        products.append({
            "code": code,
            "type": prod_type,
            "country": country,
            "year": year,
            "serial": serial,
            "status": status
        })


def hien_thi_goc():
    print("\n=== DỮ LIỆU GỐC TỪ MÁY QUÉT ===")
    print(raw_batch)


def hien_thi_bao_cao():
    if not products:
        chuan_hoa_va_giai_ma()
    
    print("\n" + "="*80)
    print("BÁO CÁO KIỂM KÊ KHO HÀNG")
    print("="*80)
    print(f"{'MÃ SP':<15} {'XUẤT XỨ':<10} {'NĂM SX':<8} {'SERIAL':<8} {'TRẠNG THÁI':<20}")
    print("-"*80)
    
    valid_count = 0
    for p in products:
        print(f"{p['code']:<15} {p['country']:<10} {p['year']:<8} {p['serial']:<8} {p['status']:<20}")
        if p['status'] == "Pass":
            valid_count += 1
    
    print("-"*80)
    print(f"Đã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {len(products)} sản phẩm.")
    print("="*80)


def tra_cuu_serial():
    if not products:
        chuan_hoa_va_giai_ma()
    
    tail = input("\nNhập 2 số cuối của Serial cần tìm: ").strip()
    
    found = False
    for p in products:
        if len(p['serial']) >= 2 and p['serial'][-2:] == tail:
            print("\n" + "="*60)
            print("KẾT QUẢ TÌM KIẾM")
            print("="*60)
            print(f"Mã SP       : {p['code']}")
            print(f"Loại SP     : {p['type']}")
            print(f"Xuất xứ     : {p['country']}")
            print(f"Năm SX      : {p['year']}")
            print(f"Serial      : {p['serial']}")
            print(f"Trạng thái  : {p['status']}")
            print("="*60)
            found = True
    
    if not found:
        print(f"\nKhông tìm thấy sản phẩm nào có đuôi Serial: {tail}")


while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        hien_thi_goc()
    elif choice == "2":
        hien_thi_bao_cao()
    elif choice == "3":
        tra_cuu_serial()
    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break
    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")