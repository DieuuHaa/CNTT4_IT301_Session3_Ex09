
"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí đầu tiên của giao dịch có mã bằng target sau khi chuẩn hóa."""
    # Trường hợp cơ sở: đã đến cuối danh sách.
    if index >= len(codes):
        return -1

    # Phần ghép: nếu mã hiện tại trùng thì trả về vị trí hiện tại.
    if normalize(codes[index]) == normalize(target):
        return index

    # Nếu chưa tìm thấy thì tiếp tục kiểm tra vị trí tiếp theo.
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Đếm số giao dịch có mã bằng target sau khi chuẩn hóa."""
    # Trường hợp cơ sở: đã đến cuối danh sách.
    if index >= len(codes):
        return 0

    # Phần ghép: đếm mã hiện tại và kết quả của phần còn lại.
    if normalize(codes[index]) == normalize(target):
        return 1 + count_matches(codes, target, index + 1)

    return count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    # Chuẩn hóa mã cần tìm.
    target = normalize(target)

    # Nếu mã trống thì yêu cầu nhập lại.
    if target == "":
        return "Mã giao dịch trống, vui lòng nhập lại."

    # Tìm vị trí đầu tiên của mã.
    index = find_transaction(codes, target)

    # Nếu không tìm thấy thì thông báo.
    if index == -1:
        return f"Không tìm thấy giao dịch {target}."

    # Đếm số lần mã xuất hiện.
    matches = count_matches(codes, target)

    # Nếu mã xuất hiện nhiều lần thì nhắc kiểm tra trùng.
    if matches > 1:
        return (
            f"Tìm thấy {target} ở dòng {index + 1} "
            f"(mã xuất hiện {matches} lần, cần kiểm tra trùng)."
        )

    # Nếu mã chỉ xuất hiện một lần.
    return f"Tìm thấy {target} ở dòng {index + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
