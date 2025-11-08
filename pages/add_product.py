#Trang Quản lý sản phẩm (add_product.py)

#Bảng TOP sản phẩm: Dùng chung cấu trúc dữ liệu với Dashboard và áp dụng chức
# năng tìm kiếm (lọc theo tên hoặc danh mục) tương tự Dashboard.
# – Lưu trạng thái: Dữ liệu tạm thời (sản phẩm thêm mới) phải được lưu bằng st.session_state.du_lieu để không bị mất khi chuyển trang.

import streamlit as st 
import pandas as pd 
import numpy as np 

st.set_page_config(layout="wide")

st.title("📦 Quản lý sản phẩm")
st.sidebar.page_link("pages/add_product.py",label="Quản lý sản phẩm")


st.header("🔥TOP 5 SẢN PHẨM BÁN CHẠY")



if "list_new_product" not in st.session_state:  #Lưu trạng thái
    st.session_state.list_new_product = []
    
with st.expander("Thêm mặt hàng mới"):
    new_product = st.text_input("")
q = st.number_input("Số lượng", min_value =0)
danh_muc = st.selectbox("Danh mục", ["Quần áo", "Giày dép", "Phụ kiện", "Điện tử"])
gia = st.text_input("Nhập giá sản phẩm")
tinh_trang = st.selectbox("Chọn tình trạng", ["Còn hàng", "Sắp hết hàng", "Hết hàng"])

btn = st.button("Thêm mặt hàng")

if btn:
    if gia != '' and new_product!='':
        data = {
            "Tên sản phẩm": new_product,
            "Số lượng bán": q,
            "Danh mục": danh_muc,
            "Giá bán": gia,
            "Tình trạng": tinh_trang
        }
        st.session_state.list_new_product.append(data) #Thêm dữ liệu vào List mỗi lần nhập
        st.success("Đã thêm dữ liệu thành công") 
    else:
        st.warning("Nhập tên hàng và giá bán")
# Hện thị bảng dữ liệu được thêm vào
    
if st.session_state.list_new_product:
    st.table(st.session_state.list_new_product)


#🔥TOP 5 SẢN PHẨM BÁN CHẠY
st.divider() 
st.write("🔎Tìm sản phẩm:")

lst_product = ["Áo thun nam cổ tròn", "Giày sneaker nữ trắng", "Balo laptop 15 inch", "Tai nghe Bluetooth T5", "Áo sơ mi cao nữ"]
product_name = st.selectbox("Nhập tên sản phẩm cần tìm", lst_product)
bnt =st.button("Tìm")

data = {
    "Tên sản phẩm": ["Áo thun nam cổ tròn", "Giày sneaker nữ trắng", "Balo laptop 15 inch", "Tai nghe Bluetooth T5", "Áo sơ mi cao nữ"],
    "Số lượng bán": [3200, 2850, 2100, 1900, 1630],
    "Danh mục": ["Quần áo", "Giày dép", "Phụ kiện", "Điện tử", "Quần áo"],
    "Giá bán": [250_000, 650_000, 480_000, 850_000, 290_000],
    "Tình trạng": ["Còn hàng", "Còn hàng", "Còn hàng", "Còn hàng", "Sắp hết hàng"]
}
st.table(data)

if bnt and product_name:
    idx = data["Tên sản phẩm"].index(product_name)
    search = {
        "Tên sản phẩm": product_name,
        "Số lượng bán": data["Số lượng bán"][idx],
        "Danh mục": data["Danh mục"][idx],
        "Giá bán": data["Giá bán"][idx],
         "Tình trạng": data["Tình trạng"][idx]
    }
    st.table(search)