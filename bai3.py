# INPUT: raw_data (str)
# OUPUT: Menu chức năng, Báo cáo chuẩn hóa, Kết quả tìm kiếm

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print('===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====')
    print('1. Hiển thị chuỗi dữ liệu gốc')
    print('2. Chuẩn hóa dữ liệu và in báo cáo')
    print('3. Tìm kiếm nhân viên theo mã ID')
    print('4. Thoát chương trình')
    choice = input('Chọn chức năng: ')
    raw_data = raw_data.strip()
    employee_info = raw_data.split('|')

    if choice == '1':
        print(raw_data)

    elif choice == '2':
        
        print("=" * 75)
        print(f"{'ID':<12}{'HỌ TÊN':<25}{'SỐ ĐIỆN THOẠI':<20}{'PHÒNG BAN':<15}")
        print("=" * 75)
          
        for info in employee_info:
            part = info.split(';')
            emp_id = part[0].strip().upper()
            full_name = part[1].strip().title()
            phone_number = part[2].strip().replace('-','')
            department = part[3].strip().upper()
            if phone_number.isdigit():
                phone_number = '******' + phone_number[-4:]
            else:
                phone_number = 'Invalid format'

            print(f"{emp_id:<12}{full_name:<25}{phone_number:<20}{department:<15}")
        print("=" * 75)

    elif choice == '3':
        search_key = input('Nhập mã nhân viên cần tìm: ').strip().upper()
        flag = 0;
        for info in employee_info:
            part = info.split(';')
            emp_id = part[0].strip().upper()
            full_name = part[1].strip().title()
            phone_number = part[2].strip().replace('-','')
            department = part[3].strip().upper()
            if phone_number.isdigit():
                phone_number = '******' + phone_number[-4:]
            else:
                phone_number = 'Invalid format'
            if emp_id == search_key:
                print('=== Thông tin nhân viên ===')
                print(
                    f'ID: {emp_id}\n'
                    f'Họ tên: {full_name}\n'
                    f'Điện thoại: {phone_number}\n'
                    f'Phòng ban: {department}'
                )
                flag = 1
                
        if not flag:
            print('Không tìm thấy nhân viên')
    elif choice == '4':
        print('Kết thúc chương trình')
        break
    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')