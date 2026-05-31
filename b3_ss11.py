product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    choice = int(input(f'''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
Nhap lua chon cua ban: '''))
    match choice:
        case 1:
            if not product_list:
                print("Danh sach san pham dang trong")
                break
            else:
                for index,product in enumerate(product_list):
                    print(f'''
Danh sach san pham hien tai:
{index+1}. Ma SP: {product['product_id']} | Ten: {product['product_name']} | Gia: {product['price']} | So luong: {product['quantity']}''')
        case 2:
            new_id = input("Ma san pham moi: ").strip().upper()
            new_name = input("Ten san pham moi: ").strip()
            new_price = input("Nhap gia san pham: ").strip()
            new_s1 = int(input('Nhap so luong san pham'))
            for index,product in enumerate(product_list):
                if product['product_id'] == new_id:
                    print(f'Ma san pham {new_id} da ton tai!')
                    break
            else:
                if not new_price.isdigit() or int(new_price) <= 0 or new_s1 <= 0:
                    print("Giá và Số lượng không hợp lệ")
                else:
                    product_list.append({
                        "product_id": new_id,
                        "product_name": new_name,
                        "price": int(new_price),
                        "quantity": new_s1
                    })
                    print("Them san pham thanh cong")
            
        case 3:
            update_id = input("Nhap ma san pham can cap nhat: ").strip().upper()
            count = 0
            for product in product_list:
                if product["product_id"] == update_id:
                    count += 1
                    new_name = input("Nhap ten san pham moi: ").strip()
                    new_price = int(input("Nhap gia moi: "))
                    new_quantity = int(input("Nhap so luong moi: "))

                    if new_price <= 0 or new_quantity <= 0:
                        print("Gia/So luong khong hop le")
                    else:
                        product["product_name"] = new_name
                        product["price"] = new_price
                        product["quantity"] = new_quantity

                        print("Cap nhat san pham thanh cong")
            if count == 0:
                print("Khong tim thay ma san pham can cap nhat!")

        case 4:
            delete_id = input("Nhap ma san pham can xoa: ").strip().upper()
            count = 0
            
            for product in product_list:
                if product["product_id"] == delete_id:
                    count += 1
                    product_list.remove(product)
                    print("Xoa san pham thanh cong")
                    break

            if count == 0:
                print("Khong tim thay ma san pham can xoa!")
        
        case 5:
            print("Thoat chuong trinh")
            break
        case _:
            print("Lua chon khong hop le")