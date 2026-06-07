patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def find_patient_index(records, patient_id):
    for i in range(len(records)):
        if records[i].split("-")[0] == patient_id:
            return i
    return -1


def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN ---")

    for i, record in enumerate(records, 1):
        parts = record.split("-")
        print(f"{i}. [{parts[0]}] {parts[1]:15} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")

    print("----------------------------------")


def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()
    year = input("Nhập năm sinh: ").strip()
    diagnosis = input("Nhập chẩn đoán: ").strip()

    t = 2026

    if not year.isdigit() or int(year) < 1900 or int(year) > t:
        print("Năm sinh không hợp lệ!")
        return

    name = name.replace("-", " ").title()
    diagnosis = diagnosis.replace("-", " ").capitalize()

    record = f"{patient_id}-{name}-{year}-{diagnosis}"
    records.append(record)

    print("Thêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu:", record)


def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    parts = records[index].split("-")

    print("Tìm thấy:", parts[1])
    print("Chẩn đoán cũ:", parts[3])

    new_diag = input("Nhập chẩn đoán mới: ").strip()

    if not new_diag:
        print("Chẩn đoán không được để trống!")
        return

    parts[3] = new_diag.replace("-", " ").capitalize()

    records[index] = "-".join(parts)

    print("Cập nhật thành công!")
    print("Dữ liệu mới:", records[index])


def generate_age_report(records):
    print("\n--- BÁO CÁO ĐỘ TUỔI ---")

    tre_em = 0
    truong_thanh = 0
    nguoi_gia = 0

    t = 2026

    for record in records:
        parts = record.split("-")
        year = int(parts[2])
        age = t - year

        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            nguoi_gia += 1

    print(f"Trẻ em: {tre_em}")
    print(f"Trưởng thành: {truong_thanh}")
    print(f"Người cao tuổi: {nguoi_gia}")
    print("-------------------------")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN =====")
        print("1. Xem danh sách")
        print("2. Thêm bệnh nhân")
        print("3. Cập nhật chẩn đoán")
        print("4. Báo cáo độ tuổi")
        print("5. Thoát")

        choice = input("Chọn (1-5): ")
        match choice :
            case "1":
                display_records(patient_records)
            case "2":
                add_patient(patient_records)
            case "3":
                update_diagnosis(patient_records)
            case "4":
                generate_age_report(patient_records)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()