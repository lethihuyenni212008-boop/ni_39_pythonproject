
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📊",
    layout="wide"
)

# 1. TẠO DỮ LIỆU SINH VIÊN
data = {
    "Họ và tên": [
        "Lê Thị Huyền Ni",
        "Trần Thị Bình",
        "Lê Hoàng Cường",
        "Phạm Minh Dũng",
        "Hoàng Quốc Dũng",
        "Vũ Thị Hoa",
        "Đặng Văn Hùng",
        "Bùi Thị Lan",
        "Đỗ Minh Quân",
        "Ngô Thị Trang"
    ],
    "Chuyên cần": [9.0, 10.0, 8.0, 7.0, 6.0,
                   9.5, 8.5, 10.0, 7.5, 8.0],
    "Giữa kỳ": [8.0, 9.0, 6.5, 5.0, 4.0,
                7.5, 7.0, 8.5, 6.0, 5.5],
    "Cuối kỳ": [8.5, 9.5, 7.0, 6.0, 4.5,
                8.0, 7.5, 9.0, 5.5, 6.5]
}

df = pd.DataFrame(data)

# 2. TÍNH ĐIỂM TỔNG KẾT
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
).round(2)

# 3. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 4. TÍNH TOÁN THỐNG KÊ
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5).sum()

# 5. GIAO DIỆN WEB APP
st.title("📊 QUẢN LÝ ĐIỂM SINH VIÊN")
st.markdown("---")

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# Hiển thị thống kê
st.subheader("2. Thống kê kết quả học tập")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_cao_nhat['Tổng kết']:.2f}")
col3.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tổng kết']:.2f}")
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write("Sinh viên có điểm cao nhất:", sv_cao_nhat["Họ và tên"])
st.write("Sinh viên có điểm thấp nhất:", sv_thap_nhat["Họ và tên"])

# 6. CHỌN SINH VIÊN BẰNG SELECTBOX
st.subheader("3. Tra cứu điểm sinh viên")

chon_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"]
)

sv = df[df["Họ và tên"] == chon_sv].iloc[0]

st.write("Thông tin điểm của:", chon_sv)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Chuyên cần", f"{sv['Chuyên cần']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giữa kỳ']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuối kỳ']:.1f}")
c4.metric("Tổng kết", f"{sv['Tổng kết']:.2f}")
c5.metric("Xếp loại", sv["Xếp loại"])

# 7. VẼ BIỂU ĐỒ CỘT BẰNG MATPLOTLIB
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    df["Họ và tên"],
    df["Tổng kết"],
    color="cornflowerblue"
)

ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()

ax.bar_label(bars, fmt="%.2f", padding=3)

plt.tight_layout()
st.pyplot(fig)

# 8. THÔNG TIN NGƯỜI TẠO ỨNG DỤNG
st.markdown("---")
st.caption(
    "Người tạo ứng dụng: [LÊ THỊ HUYỀN NI] | "
    "MSSV: [051308008184]"
)
