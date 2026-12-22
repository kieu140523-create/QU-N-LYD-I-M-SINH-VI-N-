import streamlit as st
import pandas as pd

# 1. Hiển thị tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ tên": [
        "Nguyễn Thị Diễm Kiều",
        "Trần Minh Khang",
        "Lê Hoàng Bảo Trân",
        "Phạm Quốc Anh",
        "Võ Ngọc Ánh Dương",
        "Đặng Thanh Tùng",
        "Bùi Phương Thảo",
        "Hoàng Gia Huy",
        "Đỗ Thị Kim Ngân",
        "Ngô Đức Mạnh"
    ],
    "Chuyên cần": [9.5, 8.0, 9.0, 7.0, 8.5, 6.0, 9.0, 7.5, 5.0, 8.0],
    "Giữa kỳ":    [9.0, 7.5, 8.5, 6.5, 8.0, 5.0, 8.5, 6.0, 4.0, 7.0],
    "Cuối kỳ":    [9.2, 7.0, 8.8, 5.5, 7.5, 4.5, 9.0, 6.5, 3.5, 7.5]
}

df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

# Hàm xếp loại sinh viên
def xep_loai_sv(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = [xep_loai_sv(diem) for diem in df["Tổng kết"]]

# 2. Hiển thị bảng điểm của 10 sinh viên
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 3, 4, 5. Thống kê: Điểm trung bình lớp, Cao nhất, Thấp nhất, Số sinh viên đạt (>= 5.0)
st.subheader("Thống kê chung của lớp")

diem_tb_lop = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb_lop:.2f}")
    st.metric("Số sinh viên đạt (Tổng kết ≥ 5.0)", f"{so_sv_dat} / {len(df)} sinh viên")
with col2:
    st.success(f"**Điểm cao nhất:** {sv_cao_nhat['Họ tên']} ({sv_cao_nhat['Tổng kết']} điểm)")
    st.warning(f"**Điểm thấp nhất:** {sv_thap_nhat['Họ tên']} ({sv_thap_nhat['Tổng kết']} điểm)")

# 6 & 7. Tạo danh sách xổ xuống (Selectbox) và hiển thị chi tiết điểm của sinh viên được chọn
st.subheader("Tra cứu điểm từng sinh viên")
sv_duoc_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"])

thong_tin_sv = df[df["Họ tên"] == sv_duoc_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", thong_tin_sv["Chuyên cần"])
c2.metric("Giữa kỳ", thong_tin_sv["Giữa kỳ"])
c3.metric("Cuối kỳ", thong_tin_sv["Cuối kỳ"])
c4.metric("Tổng kết", thong_tin_sv["Tổng kết"])
c5.metric("Xếp loại", thong_tin_sv["Xếp loại"])

# 8. Hiển thị biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ cột điểm tổng kết của 10 sinh viên")
du_lieu_bieu_do = df.set_index("Họ tên")["Tổng kết"]
st.bar_chart(du_lieu_bieu_do)

# 9. Hiển thị họ tên và MSSV của người tạo ứng dụng ở cuối trang với kích thước chữ nhỏ
st.divider()
st.caption("Người thực hiện: Nguyễn Thị Diễm Kiều - MSSV: 082308013310")
