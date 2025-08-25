import random
from collections import defaultdict

# Các thông tin đầu vào
classes = ["Toeic", "IELTS", "A1", "A2", "B1", "B2", "C"]
skills = ["Listening", "Speaking", "Reading", "Writing"]
teachers = ["GV1", "GV2", "GV3", "GV4", "GV5", "GV6", "GV7"]
rooms = [1, 2, 3, 4, 5, 6, 7]

# Các buổi học có thể (đã sửa lại CN có cả tiết 2)
weekdays = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "CN"]
sessions = {
    "Thứ 2": ["Tiết 3 (17-19h)", "Tiết 4 (19-21h)"],
    "Thứ 3": ["Tiết 3 (17-19h)", "Tiết 4 (19-21h)"],
    "Thứ 4": ["Tiết 3 (17-19h)", "Tiết 4 (19-21h)"],
    "Thứ 5": ["Tiết 3 (17-19h)", "Tiết 4 (19-21h)"],
    "Thứ 6": ["Tiết 3 (17-19h)", "Tiết 4 (19-21h)"],
    "Thứ 7": ["Tiết 1 (8-10h)", "Tiết 2 (10-12h)"],
    "CN": ["Tiết 1 (8-10h)", "Tiết 2 (10-12h)"]
}


def generate_schedule():
    schedule = []
    teacher_availability = defaultdict(set)
    room_availability = defaultdict(set)
    class_progress = {cls: {"skills": [], "sessions": set()} for cls in classes}

    # Gán mỗi lớp một giáo viên và phòng học cố định
    class_teacher = {cls: teachers[i] for i, cls in enumerate(classes)}
    class_room = {cls: rooms[i] for i, cls in enumerate(classes)}

    # Ưu tiên sắp xếp các lớp Toeic, IELTS, C vào cuối tuần
    weekend_classes = ["Toeic", "IELTS", "C"]
    weekday_classes = [cls for cls in classes if cls not in weekend_classes]

    # Sắp xếp lịch cho các lớp ngày thường trước
    for cls in weekday_classes:
        teacher = class_teacher[cls]
        room = class_room[cls]

        for skill in skills:
            assigned = False
            attempts = 0

            while not assigned and attempts < 100:
                preferred_days = ["Thứ 2","Thứ 3","Thứ 4", "Thứ 5", "Thứ 6"] if cls in ["A1", "A2", "B1", "B2"] else weekdays
                day = random.choice(preferred_days)

                if day not in sessions:
                    attempts += 1
                    continue

                session = random.choice(sessions[day])

                # Kiểm tra giáo viên và phòng học có rảnh không
                teacher_busy = (day, session) in teacher_availability and teacher_availability[
                    (day, session)] == teacher
                room_busy = (day, session) in room_availability and room_availability[(day, session)] == room
                day_session_used = (day, session) in class_progress[cls]["sessions"]

                if not teacher_busy and not room_busy and not day_session_used:
                    # Đăng ký lịch học
                    schedule.append({
                        "Thứ": day,
                        "Buổi": session,
                        "Lớp": cls,
                        "Kỹ năng": skill,
                        "Lớp - Kỹ năng": f"{cls} ({skill})",
                        "Giáo viên": teacher,
                        "Phòng": room
                    })

                    # Cập nhật trạng thái
                    teacher_availability[(day, session)] = teacher
                    room_availability[(day, session)] = room
                    class_progress[cls]["skills"].append(skill)
                    class_progress[cls]["sessions"].add((day, session))
                    assigned = True

                attempts += 1

    # Sắp xếp lịch cho các lớp cuối tuần
    for cls in weekend_classes:
        teacher = class_teacher[cls]
        room = class_room[cls]

        for skill in skills:
            assigned = False
            attempts = 0

            while not assigned and attempts < 100:
                # Ưu tiên thứ 7 và CN cho các lớp Toeic, IELTS, C
                day = random.choice(["Thứ 7", "CN"])
                session = random.choice(sessions[day])

                # Kiểm tra giáo viên và phòng học có rảnh không
                teacher_busy = (day, session) in teacher_availability and teacher_availability[
                    (day, session)] == teacher
                room_busy = (day, session) in room_availability and room_availability[(day, session)] == room
                day_session_used = (day, session) in class_progress[cls]["sessions"]

                if not teacher_busy and not room_busy and not day_session_used:
                    # Đăng ký lịch học
                    schedule.append({
                        "Thứ": day,
                        "Buổi": session,
                        "Lớp": cls,
                        "Kỹ năng": skill,
                        "Lớp - Kỹ năng": f"{cls} ({skill})",
                        "Giáo viên": teacher,
                        "Phòng": room
                    })

                    # Cập nhật trạng thái
                    teacher_availability[(day, session)] = teacher
                    room_availability[(day, session)] = room
                    class_progress[cls]["skills"].append(skill)
                    class_progress[cls]["sessions"].add((day, session))
                    assigned = True

                attempts += 1

    return schedule


def print_schedule(schedule):
    print("Thứ / Buổi\tTiết\tLớp\tKỹ năng\tLớp - Kỹ năng\tGiáo viên\tPhòng")
    for entry in sorted(schedule, key=lambda x: (weekdays.index(x["Thứ"]) if x["Thứ"] in weekdays else 7, x["Buổi"])):
        print(
            f"{entry['Thứ']}\t{entry['Buổi']}\t{entry['Lớp']}\t{entry['Kỹ năng']}\t{entry['Lớp - Kỹ năng']}\t{entry['Giáo viên']}\t{entry['Phòng']}")

# Tạo và hiển thị lịch học
schedule = generate_schedule()
print_schedule(schedule)