"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def check_phone(text):
    """Chuẩn hóa bỏ khoảng trắng và kiểm tra số điện thoại 10 chữ số, bắt đầu bằng 0."""
    phone = str(text).strip().replace(" ", "")
    if len(phone) != 10 or not (phone.isascii() and phone.isdigit()) or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen_codes = set()

    for raw_part in str(text).split(","):
        part = raw_part.strip()
        if not part:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        tokens = part.split()
        if len(tokens) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        raw_code, raw_qty = tokens
        code = raw_code.upper()

        # Mã thuốc gồm 2 đến 8 chữ cái hoặc chữ số ASCII
        if not (2 <= len(code) <= 8) or not (code.isascii() and code.isalnum()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        # Số lượng bắt đầu bằng x/X và nằm trong khoảng 1 đến 10
        if not raw_qty.lower().startswith("x"):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        qty_text = raw_qty[1:]
        if not (qty_text.isascii() and qty_text.isdigit()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        qty = int(qty_text)
        if not 1 <= qty <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        # Phát hiện thuốc lặp trong cùng đơn bằng set
        if code in seen_codes:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen_codes.add(code)
        items.append((code, qty))

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    # Kiểm tra toàn bộ dữ liệu trước khi tăng bộ đếm mã đơn
    phone = check_phone(phone_text)
    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"
    book["next"] += 1
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = check_phone(phone_text)
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}

    for order_id in order_ids:
        for code, qty in book["orders"][order_id]["items"]:
            totals[code] = totals.get(code, 0) + qty

    best_code = None
    best_qty = -1
    for code, total_qty in totals.items():
        if total_qty > best_qty:
            best_code = code
            best_qty = total_qty

    return (best_code, best_qty)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = str(order_text).strip().upper()
    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    order = book["orders"].pop(order_id)
    phone = order["phone"]
    phone_orders = book["by_phone"][phone]
    phone_orders.remove(order_id)

    # Xóa luôn khóa số điện thoại khi khách không còn đơn nào
    if not phone_orders:
        del book["by_phone"][phone]

    return phone