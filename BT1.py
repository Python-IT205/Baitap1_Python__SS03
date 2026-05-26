print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 100:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

# vì để điều kiện > 100 trước và 120 sau nên kiểm tra nếu lớn hơn > 120 vẫn sẽ hiện đkien ở 100 vì > 100 để trước