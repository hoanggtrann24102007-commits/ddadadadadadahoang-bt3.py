import re


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    # Getter
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # Tích điểm
    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned

        upgraded = False
        if self.__points >= 100 and self.__tier == "Standard":
            self.__tier = "VIP"
            upgraded = True

        return earned, upgraded

    # Đổi điểm
    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount

    # Cập nhật tỷ giá
    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value

    # Kiểm tra mã thẻ
    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))


cards_database = []


while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ")

    # Chức năng 1
    if choice == "1":
        if not cards_database:
            print("Chưa có dữ liệu.")
        else:
            for i, card in enumerate(cards_database, start=1):
                print(
                    f"{i}. Mã: {card.card_id} | "
                    f"Tên: {card.name} | "
                    f"Điểm: {card.points} | "
                    f"Hạng: {card.tier}"
                )

    # Chức năng 2
    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

        card_id = input("Nhập mã thẻ: ")

        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            continue

        exist = False
        for card in cards_database:
            if card.card_id == card_id:
                exist = True
                break

        if exist:
            print("Mã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
        else:
            name = input("Nhập tên khách hàng: ")

            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)

            print("\nĐăng ký thẻ thành viên thành công!")
            print("Mã thẻ:", new_card.card_id)
            print("Tên khách hàng:", new_card.name)
            print("Điểm ban đầu:", new_card.points)
            print("Hạng thẻ:", new_card.tier)

    # Chức năng 3
    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

        card_id = input("Nhập mã thẻ: ")

        found = None
        for card in cards_database:
            if card.card_id == card_id:
                found = card
                break

        if found is None:
            print("Không tìm thấy thẻ!")
        else:
            bill = int(input("Nhập tổng tiền hóa đơn: "))

            earned, upgraded = found.earn_points(bill)

            print("\nKhách hàng:", found.name)
            print(f"Hóa đơn: {bill:,} VNĐ")
            print("Số điểm được tích:", earned)
            print("Tổng điểm hiện tại:", found.points)

            if upgraded:
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

            print("Hạng thẻ hiện tại:", found.tier)

    # Chức năng 4
    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

        card_id = input("Nhập mã thẻ: ")

        found = None
        for card in cards_database:
            if card.card_id == card_id:
                found = card
                break

        if found is None:
            print("Không tìm thấy thẻ!")
        else:
            points = int(input("Nhập số điểm muốn sử dụng: "))

            success, discount = found.redeem_points(points)

            if success:
                print(f"\nĐã trừ {points} điểm.")
                print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
                print("Số điểm còn lại:", found.points)
                print("Hạng thẻ hiện tại:", found.tier)
            else:
                print("\nKhông thể đổi điểm!")
                print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
                print("Điểm hiện tại của khách:", found.points)
                print("Điểm cũ được giữ nguyên.")
                print("Số điểm sau giao dịch:", found.points)

    # Chức năng 5
    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

        new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))

        MemberCard.update_point_value(new_value)

        print("\nCập nhật tỷ giá thành công!")
        print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

    # Chức năng 6
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")