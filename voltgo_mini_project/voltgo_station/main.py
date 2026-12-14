"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het
N = (2000, 4000, 8000)
MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"

def den_tram(tram):
    try:
        bs_text = input("Biển số: ").strip()
        pin_text = input("Mức pin (%): ").strip()
        loai,bs = tram.xe_den(bs_text,pin_text)
        if loai=="uu_tien":
            print(f"Đã xếp {bs} vào hàng ưu tiên.")
        else:
            print(f"Đã xếp {bs} vào hàng thường.")
    except ValueError as a:
        print(f"Lỗi: {a}")


def goi_xe(tram):
    bs = tram.goi_xe()
    if bs is None:
        print("Không có xe trong hàng chờ.")
    else:
        print(f"Mời xe {bs} vào trụ sạc.")


def xe_roi(tram):
    try:
        bs_text = input("Biển số: ").strip()
        bs = chuan_hoa_bien_so(bs_text)
        found = tram.roi_hang(bs)
        if found is True:
            print(f"Xe {bs} đã rời hàng chờ.")
        else:
            print(f"Không tìm thấy xe {bs} trong hàng chờ.")
    except ValueError as a:
        print(f"Lỗi: {a}")


def hang_cho(tram):
    so_ut,so_th = tram.so_xe_cho()
    print(f"Ưu tiên ({so_ut}): {noi(tram.hang_uu_tien.to_list())}")
    print(f"Thường ({so_th}): {noi(tram.hang_thuong.to_list())}")
    print(f"Gần đây: {noi(list(tram.gan_day))}")


def dat_lich(lich):
    try:
        bs_text = input("Biển số: ").strip()
        bs = chuan_hoa_bien_so(bs_text)
        lich.dat_lich(bs)
        print(f"Đã đặt lịch cho {bs}.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")
    except ValueError as a:
        print(f"Lỗi: {a}")


def huy_lich(lich):
    try:
        bs_text = input("Biển số: ").strip()
        bs = chuan_hoa_bien_so(bs_text)
        found = lich.huy_lich(bs)
        if found is True:
            print(f"Đã huỷ lịch của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        else:
            print(f"Không tìm thấy lịch của {bs}.")
    except ValueError as a:
        print(f"Lỗi: {a}")


def hoan_tac(lich):
    bs = lich.hoan_tac()
    if bs is None:
        print("Không có thao tác để hoàn tác.")
    else:
        print(f"Đã hoàn tác thao tác của {bs}.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")


def lam_lai(lich):
    bs = lich.lam_lai()
    if bs is None:
        print("Không có thao tác để làm lại.")
    else:
        print(f"Đã làm lại thao tác của {bs}.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")


def tinh_tien():
    try:
        tmp = input("Số kWh: ").strip()
        if not tmp.isdigit():
            raise ValueError("Số kWh phải là số nguyên không âm")
        kwh = int(tmp)
        tien = tien_sac(kwh)
        print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}")
    except ValueError as a:
        print(f"Lỗi: {a}")


def hieu_nang():
    ket_qua = do_goi_het(N)
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for i in ket_qua:
        print(f"{i[0]} | {i[1]} | {i[2]} | {i[3]}")

def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    while True:
        print(MENU)
        try:
            decision = int(input("Chọn chức năng (0-10): ").strip())
            match decision:
                case 1:
                    den_tram(tram)
                case 2:
                    goi_xe(tram)
                case 3:
                    xe_roi(tram)
                case 4:
                    hang_cho(tram)
                case 5:
                    dat_lich(lich)
                case 6:
                    huy_lich(lich)
                case 7:
                    hoan_tac(lich)
                case 8:
                    lam_lai(lich)
                case 9:
                    tinh_tien()
                case 10:
                    hieu_nang()
                case 0:
                    print("Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()
