def find_patient_index(patients, er_id):
    for i, p in enumerate(patients):
        if p.split('|')[0] == er_id.upper():
            return i
    return -1

def extract_vital_value(vital_string):
    # Tách "HR:115" -> "115" -> float
    return float(vital_string.split(':')[1])

def display_dashboard(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
    for i, p in enumerate(patients, 1):
        data = p.split('|')
        print(f"{i}. [{data[0]}] {data[1]:<12} | Nhịp tim: {data[2].split(':')[1]} bpm | Nhiệt độ: {data[3].split(':')[1]} °C")
    print("-----------------------------------------------------------------")

def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    er_id = input("Nhập mã ER: ").strip().upper()
    if not er_id: print("Mã ER không được để trống!"); return
    if find_patient_index(patients, er_id) != -1: print("Mã ca cấp cứu đã tồn tại!"); return
    
    name = input("Nhập tên bệnh nhân: ").strip()
    if not name: print("Tên bệnh nhân không được để trống!"); return
    name = name.title()
    
    try:
        hr = float(input("Nhập nhịp tim HR: "))
        temp = float(input("Nhập nhiệt độ TEMP: "))
        if hr <= 0 or temp < 36.5: raise ValueError
    except:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số > 0 và nhiệt độ >= 36.5!")
        return
        
    patients.append(f"{er_id}|{name}|HR:{int(hr)}|TEMP:{temp}")
    print("Tiếp nhận ca cấp cứu mới thành công!")

def update_vitals(patients):
    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()
    idx = find_patient_index(patients, er_id)
    if idx == -1: print("Không tìm thấy bệnh nhân."); return
    
    parts = patients[idx].split('|')
    print(f"Tìm thấy: {parts[1]} | {parts[2]} | {parts[3]}")
    choice = input("1. Nhịp tim | 2. Nhiệt độ: ")
    try:
        val = float(input("Nhập giá trị mới: "))
        if choice == '1': parts[2] = f"HR:{int(val)}"
        elif choice == '2': parts[3] = f"TEMP:{val}"
        else: print("Lựa chọn không hợp lệ!"); return
        patients[idx] = "|".join(parts)
        print("Cập nhật thành công!")
    except: print("Dữ liệu không hợp lệ!")

def trigger_red_alert(patients):
    if not patients: print("Khoa cấp cứu hiện đang trống."); return
    print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    count = 0
    for p in patients:
        parts = p.split('|')
        hr = extract_vital_value(parts[2])
        temp = extract_vital_value(parts[3])
        if hr > 100 or temp >= 39.0:
            count += 1
            print(f"{count}. [{parts[0]}] {parts[1]} | {parts[2]} | {parts[3]} | CẦN XỬ LÝ")
    if count == 0: print("Không có bệnh nhân nguy kịch.")

# --- MAIN LOOP ---
er_patients = ["ER01|Nguyen Van Quan|HR:115|TEMP:39.5", "ER02|Tran Thi Binh|HR:80|TEMP:37.0"]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
    print("1. Bảng theo dõi\n2. Tiếp nhận\n3. Cập nhật\n4. Báo động đỏ\n5. Xuất viện\n6. Thoát")
    choice = input("Chọn chức năng: ")
    if choice == '1': display_dashboard(er_patients)
    elif choice == '2': admit_patient(er_patients)
    elif choice == '3': update_vitals(er_patients)
    elif choice == '4': trigger_red_alert(er_patients)
    elif choice == '6': break