"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if kwh<=0 or len(bang_gia)==0:
        return 0
    bac_hien_tai = bang_gia[0]
    gioi_han = bac_hien_tai[0]
    don_gia = bac_hien_tai[1]
    if gioi_han is None:
        return kwh*don_gia
    elif kwh<=gioi_han:
        return kwh*don_gia
    else:
        tien_bac_nay = gioi_han*don_gia
        kwh_con_lai = kwh - gioi_han
        return tien_bac_nay + tien_sac(kwh_con_lai, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
