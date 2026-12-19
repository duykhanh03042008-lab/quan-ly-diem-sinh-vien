import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tao du lieu sinh vien

data = {
    "Ho_ten": [
        "nguyen duy khanh",
        "bui duy khang",
        "dang hoai nhu",
        "le bach khoa",
        "le gia bao",
        "do anh ket",
        "le thi thuy kieu",
        "do nhat minh",
        "pham minh thu",
        "nguyen van hau"
    ],
    "Chuyen_can": [10, 10, 10, 10, 10, 9, 5, 9, 7, 6],
    "Giua_ky": [10, 9, 8, 9, 7, 9, 6, 4, 8, 6],
    "Cuoi_ky": [10, 8, 7, 9, 7, 9, 7, 8, 6, 6]
}

df = pd.DataFrame(data)

# 2. Tinh diem tong ket

df["Tong_ket"] = (
    2*df["Chuyen_can"]
    + 3*df["Giua_ky"]
    + 5*df["Cuoi_ky"]
) / 10

# 3. Xep loai sinh vien

def xeploai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0 and diem < 8.5:
        return "Kha"
    elif diem >= 5.0 and diem < 7.0:
        return "Trung binh"
    elif diem < 5.0:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xeploai)

# 4. Tieu de

st.title("QUAN LY DIEM SINH VIEN")

# 5. Bang diem

st.subheader("Bang diem 10 sinh vien")

st.dataframe(df, use_container_width=True)

# 6. Thong ke

diemtrungbinh = df["Tong_ket"].mean()

diemcaonhat = df.loc[df["Tong_ket"].idxmax()]

diemthapnhat = df.loc[df["Tong_ket"].idxmin()]

sodat = (df["Tong_ket"] >= 5).sum()

st.subheader("Thong ke ket qua")

st.write("Diem trung binh lop:", round(diemtrungbinh, 2))

st.write(
    "Sinh vien cao nhat:",
    diemcaonhat["Ho_ten"],
    diemcaonhat["Tong_ket"]
)

st.write(
    "Sinh vien thap nhat:",
    diemthapnhat["Ho_ten"],
    diemthapnhat["Tong_ket"]
)

st.write("So sinh vien dat:", sodat)

# 7. Selectbox

st.subheader("Tra cuu sinh vien")

ten = st.selectbox(
    "Chon sinh vien:",
    df["Ho_ten"].tolist()
)

sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("Diem chuyen can:", sv["Chuyen_can"])
st.write("Diem giua ky:", sv["Giua_ky"])
st.write("Diem cuoi ky:", sv["Cuoi_ky"])
st.write("Diem tong ket:", sv["Tong_ket"])
st.write("Xep loai:", sv["Xep_loai"])

# 8. Bieu do

st.subheader("Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_xlim(0, 10)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)

# 9. Thong tin nguoi tao

st.markdown("---")

st.caption("Nguoi tao: BO DUY KHANH | MSSV: 051208000157")
