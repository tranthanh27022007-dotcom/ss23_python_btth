from datetime import datetime

def evaluate_flex_time(
        attendance_book):
    print(
        "\n--- ĐÁNH GIÁ FLEX-TIME ---"
    )
    max_allowed = datetime.strptime(
        "10:00",
        "%H:%M"
    )
    for employee in attendance_book:
        clock_in_time = (
            employee["times"][0]
        )
        clock_out_time = (
            employee["times"][1]
        )
        if clock_out_time is None:
            print(
                f"{employee['id']} - "
                f"Chưa chấm công ra."
            )
            continue
        start_time = (
            datetime.strptime(
                clock_in_time,
                "%H:%M"
            )
        )
        end_time = (
            datetime.strptime(
                clock_out_time,
                "%H:%M"
            )
        )
        if start_time > max_allowed:
            print(
                f"{employee['id']} "
                f"- Vi phạm: "
                f"Đến muộn quá "
                f"90 phút."
            )
            continue
        working_hours = (
            end_time -
            start_time
        ).seconds / 3600
        if working_hours < 9:
            print(
                f"{employee['id']} "
                f"- Vi phạm: "
                f"Về sớm, chưa "
                f"hoàn thành đủ "
                f"9 tiếng bù giờ."
            )
        else:
            print(
                f"{employee['id']} "
                f"- Hợp lệ: "
                f"Hoàn thành "
                f"ca làm việc."
            )