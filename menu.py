import streamlit as st

def renderMenu():
    st.sidebar.title("🛍️ Cửa hàng ABC")

    st.sidebar.subheader("MENU CHÍNH")
    st.sidebar.write("Bảng điều khiển")
    st.sidebar.page_link("app.py", label="🏠 Trang chủ")
    st.sidebar.page_link("pages/add_product.py", label="➕ Thêm mặt hàng")
    st.sidebar.page_link("pages/sales_report.py", label="📊 Báo cáo bán hàng")
    st.sidebar.page_link("pages/profit.py", label="💰 Doanh thu & lợi nhuận")
    st.sidebar.page_link("pages/staff.py", label="👥 Nhân viên & khách hàng")

    st.sidebar.divider() 
    st.sidebar.caption("Đăng nhập: Quản lý — Nguyễn Văn A")
