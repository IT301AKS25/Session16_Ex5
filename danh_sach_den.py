
"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Danh sách tài khoản cảnh báo mẫu."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456",
            "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Chuẩn hóa và kiểm tra số tài khoản."""
    account = text.strip().replace(" ", "").replace("-", "")

    if not (9 <= len(account) <= 14 and account.isdigit()):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")

    return account


def build_index(accounts):
    """Tạo set chứa các tài khoản đã chuẩn hóa."""
    return {normalize_account(account) for account in accounts}


def check_transfer(index, account_text, amount_text):
    """Kiểm tra giao dịch chuyển tiền."""
    account = normalize_account(account_text)

    amount_text = amount_text.strip()
    if not amount_text.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    amount = int(amount_text)

    if amount < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"

    return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản mới vào danh sách cảnh báo."""
    account = normalize_account(account_text)

    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")

    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô tài khoản."""
    accounts = [normalize_account(item) for item in batch_text.split(",")]

    blocked_accounts = [
        account for account in accounts if account in index
    ]

    return len(blocked_accounts), len(accounts), blocked_accounts


def bench(sizes, queries=2000):
    """Đo thời gian tra cứu list và set bằng timeit."""
    results = []

    # Tạo các tài khoản cần tra, nằm ngoài phần đo.
    query_list = [
        str(90000000000000 + i) for i in range(queries)
    ]

    for n in sizes:
        # Dựng dữ liệu ngoài phần tính giờ.
        account_list = [
            str(10000000000000 + i) for i in range(n)
        ]
        account_set = set(account_list)

        # Chỉ đo thao tác tra cứu bằng in.
        list_time = timeit.timeit(
            lambda: [account in account_list for account in query_list],
            number=1
        )

        set_time = timeit.timeit(
            lambda: [account in account_set for account in query_list],
            number=1
        )

        results.append((
            n,
            round(list_time * 1000, 2),
            round(set_time * 1000, 2)
        ))

    return results
