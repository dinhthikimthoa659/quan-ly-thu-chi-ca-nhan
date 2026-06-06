import json

FILE_NAME = "data.json"

def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_transaction(data):
    loai = input("Nhập loại (thu/chi): ")
    so_tien = float(input("Nhập số tiền: "))
    mo_ta = input("Mô tả: ")

    data.append({
        "loai": loai,
        "so_tien": so_tien,
        "mo_ta": mo_ta
    })

    save_data(data)
    print("Đã thêm thành công!")

def view_report(data):
    tong_thu = sum(item["so_tien"] for item in data if item["loai"] == "thu")
    tong_chi = sum(item["so_tien"] for item in data if item["loai"] == "chi")

    print("\n===== BÁO CÁO =====")
    print("Tổng thu:", tong_thu)
    print("Tổng chi:", tong_chi)
    print("Số dư:", tong_thu - tong_chi)

def view_transactions(data):
    print("\n===== DANH SÁCH GIAO DỊCH =====")
    for i, item in enumerate(data, start=1):
        print(f"{i}. {item['loai']} - {item['so_tien']} VNĐ - {item['mo_ta']}")

def main():
    data = load_data()

    while True:
        print("\n===== QUẢN LÝ CHI TIÊU =====")
        print("1. Thêm giao dịch")
        print("2. Xem danh sách")
        print("3. Xem báo cáo")
        print("4. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            add_transaction(data)

        elif choice == "2":
            view_transactions(data)

        elif choice == "3":
            view_report(data)

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()