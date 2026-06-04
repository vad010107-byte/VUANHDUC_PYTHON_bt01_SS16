# Danh sách chẩn đoán hiện tại của bệnh nhân
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm thêm chẩn đoán
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa chuỗi
    raw_diagnosis = raw_diagnosis.strip().title()
    # Thêm nguyên chuỗi vào list
    current_list.append(raw_diagnosis)
    return current_list
# Chẩn đoán bác sĩ nhập
new_diagnosis = "  viEm phE QUan  "
# Cập nhật hồ sơ
updated_diagnoses = add_diagnosis(
    new_diagnosis,
    patient_diagnoses
)

print(
    "Hồ sơ bệnh án (Các chẩn đoán):",
    updated_diagnoses
)