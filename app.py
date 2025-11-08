
import streamlit as st   
from menu import renderMenu
import numpy as np
# from until.menu import renderMenu
import streamlit as st
from menu import renderMenu

st.set_page_config(layout="wide")

renderMenu()

# Ẩn sidebar multipage mặc định


# renderMenu()
# Header
st.title("📊 BẢNG ĐIỀU KHIỂN DOANH THU CỬA HÀNG")
st.caption("Theo dõi doanh thu, đơn hàng, khách hàng và sản phẩm bán chạy")

col1, col2, col3, col4 = st.columns(4)

with col1:
    revenue = 256788883
    st.metric("Tổng doanh thu tháng này VND", f"{revenue:,.0f}", "+10")
    st.button("Xem chi tiết", key="rev")
with col2:
    st.metric("Số đơn hàng", "1,250", "+12%")
    st.button("Xem chi tiết", key="orders")
with col3:
    st.metric("Số khách hàng mới", "235", "+35%")
    st.button("Xem chi tiết", key="customers")
with col4:
    st.metric("Tổng số sản phẩm bán ra", "345", "+5%")
    st.button("Xem chi tiết", key="products")


# Biểu đồ
# – Area chart: Doanh thu theo ngày trong nửa đầu một tháng (1–15). Dữ liệu có thể giả
# lập.
# – Bar chart: Doanh thu 6 tháng gần nhất (Đơn vị triệu VND)


st.divider()
st.header("📈Biểu đồ doanh thu theo ngày")

cl1, cl2, = st.columns(2)

with cl1:
    data = {
        "day": range(1, 16),
        "revenue": np.random.randint(0, 256788883, 15)
    }
    st.area_chart(data, x ="day", y ="revenue")
with cl2:
    data = {
        "day": range(1, 16),
        "revenue": np.random.randint(0, 256788883, 15)
    }
    st.bar_chart(data, x ="day", y ="revenue")
    
    
# Bảng “TOP 5 SẢN PHẨM BÁN CHẠY”
# – Dữ liệu mẫu 5 sản phẩm (Tên, Số lượng bán, Danh mục, Giá bán dạng chuỗi “xxx,xxx
# VND”, Tình trạng).
# – Ô tìm kiếm (st.text_input) cho phép lọc theo Tên hoặc Danh mục (không phân biệt
# hoa thường).
# – Hiển thị bằng st.table(...). Nếu không nhập gì, hiển thị toàn bộ 5 dòng.

st.divider() 
st.header("🔥TOP 5 SẢN PHẨM BÁN CHẠY")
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