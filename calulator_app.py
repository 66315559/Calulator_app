# calculator_app.py
import streamlit as st

def calculate(num1, num2, operation):
    """ฟังก์ชันคำนวณผลลัพธ์ตามการดำเนินการที่เลือก"""
    if operation == "บวก (+)":
        return num1 + num2
    elif operation == "ลบ (-)":
        return num1 - num2
    elif operation == "คูณ (*)":
        return num1 * num2
    elif operation == "หาร (/)":
        if num2 == 0:
            return "ไม่สามารถหารด้วยศูนย์ได้"
        return num1 / num2
    return "เลือกการดำเนินการ"

# กำหนดส่วนหัวของแอป
st.title("เครื่องคิดเลข Streamlit")
st.markdown("---") # เพิ่มเส้นคั่น

# สร้างช่องใส่ตัวเลขและตัวเลือกการดำเนินการ
col1, col2 = st.columns(2) # แบ่งหน้าจอเป็น 2 คอลัมน์สำหรับตัวเลข
col_op = st.columns(1) # คอลัมน์สำหรับตัวเลือก

# Input ตัวเลข
with col1:
    number1 = st.number_input("ป้อนตัวเลขแรก", value=0.0, step=0.1)
with col2:
    number2 = st.number_input("ป้อนตัวเลขที่สอง", value=0.0, step=0.1)

# Input ตัวเลือกการดำเนินการ
operation = st.selectbox(
    "เลือกการดำเนินการ",
    ("บวก (+)", "ลบ (-)", "คูณ (*)", "หาร (/)")
)

# ปุ่มคำนวณ
if st.button("คำนวณ"):
    try:
        # เรียกฟังก์ชันคำนวณ
        result = calculate(number1, number2, operation)
        
        # แสดงผลลัพธ์
        if isinstance(result, str):
            st.error(f"ผลลัพธ์: {result}")
        else:
            st.success(f"ผลลัพธ์: **{result}**")
            
    except Exception as e:
        st.error(f"เกิดข้อผิดพลาด: {e}")