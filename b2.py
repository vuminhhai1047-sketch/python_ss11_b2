


# Dictionary employee gồm những key là employee_id , full_name , department , status
# Vì employee_id = employee[0] không truyền giá trị index vào mà phải truyền key vào.
# Dictionary không thể truy cập phần tử bằng index giống như list , mà phải truy cập vào key của Dictionary
# Muốn lấy mã nhân viên thì viết câu lệnh employee_id = employee["employee_id"]
# Tại sao dòng full_name = employee["name"] lỗi là do truyền sai key của employee , key là full_name chứ không phải name
# Nếu viết "employee_status" sẽ tạo key mới chứ không cập nhật. Vì employee_status không phải key của employee nên không thể cập nhật mà tạo ra key mới và value mới
# Cập nhật trạng thái nhân viên employee["status"] = "official" 
# Vì ở trong dictionary chức năng thêm không phải là append 
# Muốn thêm lương cơ bản là 15000000 thì employee["base_salary"] = 15000000
# Dòng del employee["team"] sai vì không thể xóa được phòng ban. Vì team ko có trong key của employee mà là department
# Muốn xóa thì câu lệnh del employee["department"]




employee = {
    "employee_id" : "NV001",
    "full_name"   : "Nguyễn Văn An",
    "department"  : "Python Backend",
    "status"      : "probation"
}


# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

