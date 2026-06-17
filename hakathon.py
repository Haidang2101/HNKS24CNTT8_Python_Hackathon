nhan_vien =[
    "ID": "NV001",
    "name": "Nguyen Van A",
    "luong_co_ban": 400000,
    "ngay_cong": 20,
    "phu_cap": 1500000,
    "tong_luong": 11500000

]

def Tong_luong(nhan_vien):
    return nhan_vien["luong_co_ban"] * nhan_vien["ngay_cong"] + nhan_vien["phu_cap"]


def Phan_loai_luong(nhan_vien):
    if Tong_luong < 9000000:
       return "Thap"
    elif Tong_luong < 15000000:
        return "Trung binh"
    elif Tong_luong <30000000:
        return "Kha"
    elif Tong_luong >= 30000000:
        return "Cao"
    
def display_employees(nhan_vien):
    if len(nhan_vien) == 0:
        print("Danh sach nhan vien hien dang trong.")
        return

    print("\n--- DANH SACH NHAN VIEN ---")
    for i in range(len(nhan_vien)):
        nhan_vien = nhan_vien[i]

        Tong_luong = Tong_luong()
        Pll = Phan_loai_luong()
        print(f"{i + 1}. [{nhan_vien['ID']}] | {nhan_vien['name']} | Luong_co_ban: {nhan_vien['luong_co_ban']} | Ngay_cong: {nhan_vien['ngay_cong']} | Phu_cap: {nhan_vien['hoa']} | Tong_luong: {nhan_vien[Tong_luong]} | Pll: {Phan_loai_luong:.2f} |")



def delete_employee(nhan_vien):
    print("\n--- XOA NHAN VIEN ---")

    ma = input("Nhap ID nhan vien can xoa: ").strip().upper()
    vi_tri = (nhan_vien, ma)

    if vi_tri == -1:
        print(f"Khong tim thay nhan vien mang ma {ma}!")
        return

    sv = nhan_vien[vi_tri]
    xac_nhan = input(f"Ban co chac muon xoa nhan vien {nhan_vien['ten']}? (co/khong): ").strip().lower()

    if xac_nhan == "co":
        nhan_vien.pop(vi_tri)
        print(f"Da xoa nhan vien {ma} thanh cong!")
    else:
        print("Huy bo thao tac xoa.")

def main():
    while True:
        print("\n--- QUAN LY NHAN VIEN ---")
        print("1. Hien thi danh sach nhan vien")
        print("2. Them nhan vien moi")
        print("3. Cap nhat thong tin va ngay cong")
        print("4. Xoa nhan vien")
        print("5. Tim kiem nhan vien")
        print("6. Thong ke luong va nhan su")
        print("7. Thoat")

        choice = input("Chon chuc nang (1-7): ").strip()

        if choice == "1":
            display_employee(nhan_vien)
        elif choice == "2":
            add_employees(nhan_vien)
        elif choice == "3":
            update_employee_info(nhan_vien)
        elif choice == "4":
            delete_employee(nhan_vien)
        elif choice == "5":
            search_employee(nhan_vien)
        elif choice == "6":
            generate_statistics(nhan_vien)
        elif choice == "7":
            print("Thoat chuong trinh.")
            break
        else:
            print("Lua chon khong hop le! Vui long chon lai.")

main()            