# Dockerfile

# 1. ใช้ Base Image: เลือก Python 3.10 slim สำหรับขนาดที่เล็กลง
FROM python:3.10-slim

# 2. ตั้งค่า Environment Variable เพื่อป้องกันปัญหาการ Buffer Output
ENV PYTHONUNBUFFERED 1

# 3. กำหนด Working Directory ภายในคอนเทนเนอร์
WORKDIR /app

# 4. คัดลอกไฟล์ requirements.txt ไปยัง Working Directory
COPY requirements.txt ./

# 5. ติดตั้ง Dependencies จาก requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 6. คัดลอกไฟล์โค้ดแอปพลิเคชันทั้งหมดไปยัง Working Directory
COPY . .

# 7. ระบุพอร์ตที่ Streamlit ใช้ (โดยปกติคือ 8501)
EXPOSE 8501

# 8. คำสั่งสำหรับรันแอปพลิเคชันเมื่อคอนเทนเนอร์เริ่มต้น
# ใช้ streamlit run และระบุชื่อไฟล์ Python ของเรา
# ให้ Streamlit ฟังบน 0.0.0.0 เพื่อให้สามารถเข้าถึงจากภายนอกคอนเทนเนอร์ได้
CMD ["streamlit", "run", "calulator_app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
