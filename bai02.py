is_data_imported = False

while True:
    print("+===================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE  |")
    print("+===================================================+")
    print("|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê  |")
    print("|  2. Chuẩn hóa tên shop                             |")
    print("|  3. Kiểm tra mã giảm giá hợp lệ                    |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm |")
    print("|  5. Thoát chương trình                              |")
    print("+===================================================+")
    
    choice = input("> Mời bạn chọn chức năng (1-5): ")
    
    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ")
            # Bẫy 1: Tên shop trống hoặc gõ toàn khoảng trắng
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ")
            
            description = input("Nhập mô tả sản phẩm: ")
            # Bẫy 2: Mô tả sản phẩm trống hoặc gõ toàn khoảng trắng
            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ")
            list_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

            # Người dùng đã gõ đầy đủ dữ liệu -> Bật cờ hiệu thành công
            is_data_imported = True
            list_vouchers = ""  # Khởi tạo chuỗi lưu voucher trống tại đây sau khi có sản phẩm

            print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
            print(f"Tên shop sau khi loại bỏ khoảng trắng: {shop_name.strip()}")
            print(f"Tên sản phẩm chuẩn hóa viết hoa đầu từ: {product_name.strip().title()}")
            print(f"Mô tả sản phẩm sau khi loại bỏ khoảng trắng: {description.strip()}")
            print(f"Độ dài mô tả sản phẩm: {len(description)}")
            print(f"Danh mục sản phẩm sau khi chuẩn hóa: {category.strip().lower()}")
            
            # Tách từ khóa bằng dấu phẩy và dọn sạch khoảng trắng dư thừa
            keywords_split = [kw.strip() for kw in list_keywords.split(",") if kw.strip()]
            keywords_clean = "".join(keywords_split)
            print(f"Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {keywords_clean}")
            print(f"Số lượng từ khóa tìm kiếm: {len(keywords_split)}")
            print(f"Mô tả sản phẩm chữ thường: {description.lower()}")
            print(f"Mô tả sản phẩm chữ hoa: {description.upper()}\n")

        case "2":
            # Bẫy lỗi: Dựa vào cờ hiệu check xem đã vào Chức năng 1 để nhập tên shop chưa
            if not is_data_imported:
                print("Cảnh báo: Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
                continue
                
            print(f"Tên shop ban đầu: {shop_name}")
            
            # Tiến hành chuẩn hóa tên shop theo các bước nghiệp vụ
            shop_clean = shop_name.strip().lower()
            # Mẹo: Băm tên shop thành list các từ rồi nối lại bằng '-' để xử lý khoảng trắng kép ở giữa
            shop_words = shop_clean.split()
            shop_dash = "-".join(shop_words)
            
            # Thêm tiền tố shop- ở đầu nếu chuỗi chưa bắt đầu bằng cụm từ này
            if not shop_dash.startswith("shop-"):
                shop_final = "shop-" + shop_dash
            else:
                shop_final = shop_dash
                
            print(f"Tên shop sau khi được chuẩn hóa: \"{shop_final}\"")

        case "3":
            # Bẫy lỗi: Check xem đã có đoạn mô tả từ Chức năng 1 chưa
            if not is_data_imported:
                print("Cảnh báo: Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
                continue
                
            new_voucher = input("Nhập một mã giảm giá cần kiểm tra: ")
            
            # Sử dụng chuỗi rẽ nhánh if-elif để bắt lỗi theo các quy tắc khắt khe của đề
            if len(new_voucher) == 0:
                print("Mã giảm giá không được rỗng")
            elif " " in new_voucher:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif not (6 <= len(new_voucher) <= 12):
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif not new_voucher.isupper():
                print("Mã giảm giá phải được viết hoa toàn bộ")
            elif not new_voucher.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                # Vòng lặp thủ công kiểm tra mã chỉ chứa chữ cái và chữ số
                is_alnum = True
                for char in new_voucher:
                    if not char.isalnum():
                        is_alnum = False
                        break
                        
                if not is_alnum:
                    print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
                else:
                    print("Mã giảm giá hợp lệ")
                    # Tiến hành lưu cộng dồn mã mới vào chuỗi list_vouchers
                    if list_vouchers == "":
                        list_vouchers = new_voucher
                    else:
                        list_vouchers = list_vouchers + ", " + new_voucher
                    print(f"Danh sách mã giảm giá hiện tại: {list_vouchers}")

        case "4":
            # Bẫy lỗi: Check xem có đoạn mô tả sản phẩm để tìm kiếm và thay thế chưa
            if not is_data_imported:
                print("Cảnh báo: Vui lòng chạy Chức năng 1 để nhập dữ liệu trước!")
                continue
                
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")
            
            # Đếm tần suất xuất hiện trực tiếp trên biến description
            count_word = description.count(find_word)
            
            if count_word > 0:
                description = description.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {count_word}")
                print(f"Mô tả sau khi thay thế:\n{description}")
            else:
                print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            # Bẫy 3 & Bẫy 4: Nhập chữ bậy bạ 'abc', nhập ký tự lạ '@', hay nhập số thập phân '2.5'
            print("Lựa chọn không hợp lệ!")



# 1. PHÂN TÍCH ĐẦU VÀO VÀ ĐẦU RA (INPUT / OUTPUT)
#    - Để mấy chức năng 2, 3, 4 không bị lỗi sập app (NameError) khi mới mở chương trình lên,
#      tụi mình sẽ tạo sẵn mấy cái hộp rỗng đặt ở ngoài vòng lặp để chứa dữ liệu xài chung:
#      shop_name, product_name, description, category, list_keywords, list_vouchers.
#    - Giao diện Menu:
#      + Đầu vào: Người dùng gõ một phím bất kỳ (biến choice).
#      + Đầu ra: Hiện ra cái bảng menu hình hộp chữ nhật vuông vức giống hệt trong ảnh.
#    - Chọn số 1 (Nhập liệu sản phẩm và xem thống kê):
#      + Đầu vào: Nhập liền tay 5 thông tin: tên shop, tên sản phẩm, mô tả, danh mục, và từ khóa tìm kiếm.
#      + Đầu ra: Hiện ra ngay 9 dòng kết quả sau khi đã lọc sạch khoảng trắng với định dạng hoa thường.
#    - Chọn số 2 (Chuẩn hóa tên Shop):
#      + Đầu vào: Lấy chuỗi shop_name đã nhập từ chức năng 1.
#      + Đầu ra: Hiện ra tên shop ban đầu và tên shop mới sau khi viết thường, đổi dấu cách thành '-' và thêm tiền tố 'shop-'.
#    - Chọn số 3 (Kiểm tra mã giảm giá):
#      + Đầu vào: Người dùng gõ vào 1 cái mã voucher mới (new_voucher).
#      + Đầu ra: Hiện chữ báo lý do lỗi nếu gõ sai luật; nếu gõ đúng hoàn toàn thì in "Mã giảm giá hợp lệ" rồi gom vô chuỗi list_vouchers.
#    - Chọn số 4 (Tìm và đổi từ trong mô tả sản phẩm):
#      + Đầu vào: Gõ từ muốn tìm (find_word) và từ mới muốn thế chỗ (replace_word).
#      + Đầu ra: Đổi sạch từ cũ thành từ mới trong đoạn mô tả và đếm xem từ đó có mặt mấy lần.
#    - Chọn số 5 (Thoát chương trình):
#      + Đầu ra: Hiện chữ thông báo dừng và ngắt vòng lặp kết thúc chương trình.
#
# 2. ĐỀ XUẤT CÁCH LÀM (MẸO DÙNG CÁC LỆNH CHUỖI TRONG PYTHON)
#    - Tránh bẫy bấm menu bậy (Bẫy 3 & 4): Tụi mình cứ để nguyên biến choice là chuỗi (chữ), không ép kiểu số int().
#      Xong rồi xài cấu trúc match-case. Ai mà gõ chữ 'abc', số phẩy '2.5' hay ký tự lạ thì nó tự động rơi vào cái ngách mặc định `case _` 
#      để yêu cầu nhập lại chứ không lo sập app.
#    - Bắt lỗi bỏ trống (Bẫy 1 & 2): Dùng lệnh `.strip() == ""`. Nếu người dùng nhấn Enter hay cố tình gõ toàn phím Space trắng, 
#      mình sẽ phát hiện ra ngay để chặn lại và báo thông báo lỗi cụ thể như đề bài yêu cầu.
#    - Biến dấu cách thành gạch ngang ở chức năng 2: Mình xài mẹo nhỏ là dùng `.split()` để băm tên shop thành danh sách các từ (nó tự xóa khoảng trắng thừa ở giữa), 
#      xong dùng `"-".join()` để dính tụi nó lại qua dấu gạch ngang. Cách này giải quyết được cả bẫy người dùng gõ nhiều khoảng trắng liên tiếp.
#      Sau đó dùng `.startswith("shop-")` để check xem có cần bù thêm chữ "shop-" vào đầu hay không.
#    - Check lỗi mã giảm giá ở chức năng 3: Dùng một chuỗi `if-elif` lọc qua các hàm cơ bản: `len()`, `isupper()`, `startswith()`. 
#      Để kiểm tra chỉ chứa chữ và số mà không dính ký tự đặc biệt, tụi mình dùng vòng lặp duyệt từng chữ cái rồi check `.isalnum()`.
#
# 3. LUỒNG ĐI CỦA CHƯƠNG TRÌNH (TỪ TRÊN XUỐNG DƯỚI)
#    BƯỚC 1: Đặt sẵn mấy biến chuỗi rỗng ngoài vòng lặp.
#    BƯỚC 2: Chạy một vòng lặp mãi mãi (while True):
#        In cái bảng Menu hình hộp chữ nhật bắt mắt.
#        Nhập lựa chọn choice từ bàn phím (kiểu chữ).
#        So khớp choice bằng lệnh MATCH-CASE:
#            NẾU choice LÀ "1":
#                Cho nhập 5 thông tin sản phẩm. Nếu tên shop hoặc mô tả sau khi strip() bị rỗng -> Báo lỗi, gọi continue bắt chọn lại.
#                In ra 9 dòng kết quả thống kê dữ liệu trực tiếp bằng các lệnh .strip(), .title(), .lower(), .upper().
#            NẾU choice LÀ "2":
#                Nếu chưa chạy chức năng 1 (tên shop trống) -> Báo lỗi kêu nhập trước đi.
#                Ngược lại -> Tiến hành cắt chuỗi, biến dấu cách thành '-', bù chữ 'shop-' và in tên shop chuẩn hóa.
#            NẾU choice LÀ "3":
#                Nếu chưa chạy chức năng 1 (mô tả sản phẩm trống) -> Báo lỗi bắt nhập trước.
#                Cho gõ mã giảm giá mới. Chạy qua loạt kiểm tra if-elif để bắt lỗi độ dài, khoảng trắng, chữ hoa, tiền tố SALE và ký tự lạ.
#                Nếu hoàn toàn hợp lệ -> Báo hợp lệ và cộng nối cái mã mới này vào chuỗi quản lý list_vouchers.
#            NẾU choice LÀ "4":
#                Nếu chưa chạy chức năng 1 -> Báo lỗi bắt nhập trước.
#                Cho gõ từ muốn tìm và từ thay thế.
#                Đếm số lần có mặt: count_word = description.count(find_word).
#                Nếu count_word > 0 -> Tiến hành đổi từ bằng lệnh .replace() rồi in số lần và mô tả mới ra.
#                Ngược lại -> Báo không tìm thấy từ này trong đoạn mô tả sản phẩm.
#            NẾU choice LÀ "5":
#                In chữ "Thoát chương trình" và dùng lệnh break để dừng hẳn vòng lặp.
#            TRƯỜNG HỢP CÒN LẠI (case _):
#                In "Lựa chọn không hợp lệ!" rồi tự động đẩy vòng lặp quay lại giao diện Menu ban đầu.
