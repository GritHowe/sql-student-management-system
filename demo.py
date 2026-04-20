# 学生管理系统 | 基于 Python + MySQL 实现增删改查（CRUD）
# 依赖安装：pip install pymysql

import pymysql


# 1. 连接数据库（需要配置MySQL连接信息）
def get_conn():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="MySQL用户名（改成你自己的）",
            password="MySQL密码（改成你自己的）",
            database="数据库名（需要提前创建）",
            charset="utf8mb4"
        )
        cursor = conn.cursor()
        return conn, cursor
    except Exception as e:
        print(f"❌ 数据库连接失败：{e}")
        print("👉 请检查：MySQL服务是否启动、账号密码是否正确、数据库是否存在")
        exit(1)



# 2. 创建表（第一次运行用）
def create_table():
    conn, cur = get_conn()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS student (
        id INT AUTO_INCREMENT primary key,
        name VARCHAR(50),
        age INT,
        major VARCHAR(100)
    )
    ''')
    conn.commit()
    conn.close()
    print("✅ 数据表创建成功！")


# 3. 增
def add_student(name, age, major):
    conn, cur = get_conn()
    sql = "INSERT INTO student(name, age, major) VALUES(%s, %s, %s)"
    cur.execute(sql, (name, age, major))
    conn.commit()
    print(f"✅ 添加成功：{name}")
    conn.close()


# 4. 删
def delete_student(sid):
    conn, cur = get_conn()
    sql = "DELETE FROM student WHERE id = %s"
    cur.execute(sql, (sid,))
    conn.commit()
    print(f"✅ 删除成功，学号：{sid}")
    conn.close()


# 5. 改
def update_student(sid, name, age, major):
    conn, cur = get_conn()
    sql = "UPDATE student SET name=%s, age=%s, major=%s WHERE id=%s"
    cur.execute(sql, (name, age, major, sid))
    conn.commit()
    print(f"✅ 修改成功，学号：{sid}")
    conn.close()


# 6. 查（查询所有学生）
def query_all():
    conn, cur = get_conn()
    cur.execute("SELECT * FROM student")
    students = cur.fetchall()

    print("\n" + "=" * 50)
    print("学生列表")
    print("=" * 50)

    if len(students) == 0:
        print("暂无学生数据")
    else:
        for s in students:
            print(f"学号：{s[0]} | 姓名：{s[1]} | 年龄：{s[2]} | 专业：{s[3]}")

    print("=" * 50 + "\n")

    conn.close()


# 7. 主菜单
if __name__ == "__main__":
    create_table()

    while True:
        print("\n===== 学生管理系统 =====")
        print("1. 添加学生")
        print("2. 删除学生")
        print("3. 修改学生")
        print("4. 查询所有学生")
        print("0. 退出系统")

        choice = input("输入选项：")

        if choice == "1":
            name = input("请输入姓名：")
            age = int(input("请输入年龄："))
            major = input("请输入专业：")
            add_student(name, age, major)

        elif choice == "2":
            sid = int(input("请输入要删除的学号："))
            delete_student(sid)

        elif choice == "3":
            sid = int(input("请输入要修改的学号："))
            name = input("请输入新姓名：")
            age = int(input("请输入新年龄："))
            major = input("请输入新专业：")
            update_student(sid, name, age, major)

        elif choice == "4":
            query_all()

        elif choice == "0":
            print("👋 退出成功")
            break

        else:
            print("❌ 输入错误，请重新输入")
