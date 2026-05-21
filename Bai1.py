"""
1.phan tich loi
cach duyet nay khien bao cao khong gom du lieu theo tung chi nhanh vi o vong lap ngoai khong co gom cac du lieu trong vong lap trong vao 
theo yeu cau nghiep vu vong lap ngoai nen duyet theo chi nhanh 
theo yeu cau nghiep vu vong lap trong nen duyet theo thang    
    """
branch_count = int( input( "Nhập sô lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhanh {branch}, thang {month}: "))
    print(f'Chi nhánh {branch}')   
    print(
    f"Chi nhánh {branch}, tháng {month}: "
    f"{revenue} triệu đồng"
    )          