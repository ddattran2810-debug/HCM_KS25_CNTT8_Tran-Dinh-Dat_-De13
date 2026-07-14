

class InventoryItem:
    def __init__(self,item_id,name,category,quantity,unit_price,storage_fee):
        self.id = item_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price
        self.storage_fee = storage_fee
        
        self.total_inventory_value = 0
        self.inventory_type = ""
        
    def calculate_inventory_value(self):
        self.total_inventory_value = ((self.quantity * self.unit_price) + self.storage_fee)
    def classify_inventory(self):
        if self.total_inventory_value >= 50000000:
            self.classify_inventory = "Rất cao"
        elif self.total_inventory_value >= 20000000 and self.total_inventory_value < 50000000:
            self.classify_inventory = "Cao"
        elif self.total_inventory_value >= 5000000 and self.total_inventory_value < 20000000:
            self.classify_inventory = "Trung bình"
        else:
            self.classify_inventory = "Thấp"
            
class InventoryManager():
    def __init__(self):
        self.items = []
    def add_item(self):
        item_id = input("Nhập mã hàng hoá: ")
        if item_id == "":
            print("Mã hàng hoá không được để trống")
            return
        for item in self.items:
            if item.id == item_id:
                print("Mã hàng hoá không được trùng")
                return
        name = input("Nhập tên hàng hoá: ")
        if name == "":
            print("Mã hàng hoá không được để trống")
            return
        category = input("Nhập danh mục hàng hoá: ")
        if category == "":
            print("Danh mục hàng hoá không được để trống")
            return
        
        try:
            quantity = int(input("Nhập số lượng tồn kho: "))
            if quantity > 0 and quantity <= 100000:
                print("Số lượng tồn kho phải là từ 0 đến 100")
        except ValueError:
            print("Phải là số")
            return
            
        unit_price = float(input("Nhập đơn giá nhập: "))
        if unit_price < 0:
            print("Đơn gia nhập phải lớn hơn hoặc bằng 0 ")
            return
        storage_fee = float(input("Nhập chi phí lưu kho: "))
        if storage_fee < 0:
            print("Chi phí lưu kho phải lớn hơn hoặc bằng 0 ")
            return
        
        
        item = self.items(
            item_id,
            name,
            category,
            quantity,
            unit_price,
            storage_fee
        )
        self.calculate_inventory_value()
        self.classify_inventory()
        self.items.append(item)
        print("Thêm hàng hoa thành công")
    def show_all(self):
        print("=================================== DANH MỤC HÀNG HOÁ ===================================") 
        print(f"{'Mã HH':>10}| {'Tên HH':>18} | {'Danh mục HH':>12} | {'SL tồn kho':>4} | {'Đơn giá nhập':>12} | {'Chi phí lưu kho':>15} | {'Tổng giá trị tồn kho':>15} | {'Phân loại tồn kho':>12}")    
        print("-"*95)
        
        for item in self.items:
            print(f"{self.id:>10} | {self.name:>18} | {self.category:>12} | {self.quantity:>4} | {self.unit_price:>12} | {self.storage_fee:>15} | {self.total_inventory_value:>15} | {self.inventory_type:>12}")
    def update_item(self):
        item_id = input("Nhập mã hàng hoá cần cập nhật: ")
        if item_id == "":
            print("Mã hàng hoá không được để trống")
            return
        for item in self.items:
            if item.id == item_id:
                quantity = int(input("Nhập số lượng tồn kho: "))
                if quantity > 0 and quantity <= 100000:
                    print("Số lượng tồn kho phải là từ 0 đến 100")
                unit_price = float(input("Nhập đơn giá nhập: "))
                if unit_price < 0:
                    print("Đơn gia nhập phải lớn hơn hoặc bằng 0 ")
                    return
                storage_fee = float(input("Nhập chi phí lưu kho: "))
                if storage_fee < 0:
                    print("Chi phí lưu kho phải lớn hơn hoặc bằng 0 ")
                    return
                else:
                    print("Không tìm thấy hàng hoá càn cập nhật")
        item.quantity 
        

        self.calculate_inventory_value()
        self.classify_inventory()
    print("Cập nhật thành công")
    def delete_item(self):
        item_id = input("Nhập mã hàng hoá cần xoá: ")
        for i in range(len(self.items)):
                if self.items[i].item == item_id:
                    confirm = input("Bạn có chắc muốn xoá hàng này không (Y/N): ")
                    if confirm.upper() == "Y":
                        del self.items[i]
                        print("Đã xoá hàng hoá")
                    elif confirm.upper() == "N":
                        print("Đa huỷ thao tác xoá")
                    else:
                        print("Lựa chọn không hợp lệ")
                else:
                    print("Không tìm thấy hang hoá cần xoá")
    def search_item(self):
        name= input("Nhập tên hàng hoá cần tìm kiếm")
        found = False
        pass                
                        

        
manager = InventoryManager()
menu = """
================ MENU ================
1. Hiển thị danh sách hàng hoá
2. Thêm hàng hoá mới
3. Cập nhật hàng hoá
4. Xoá hàng hoá
5. Tìm kiếm hàng hoá
6. Thoát
======================================"""

while True:
    print(menu)
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_item()
        case "3":
            manager.update_item()
        case "4":
            manager.delete_item()
        case "5":
            manager.search_item()
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý kho hàng!")
            break
        case _:
            print("Lựa chọn không hợp lệ.Vui lòng chọn từ 1-6")