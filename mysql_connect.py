import mysql.connector as c

class Student:
    my_dict = {
            1:'ROLL_NO',
            2:'FirstName',
            3:'LastName',
            4:'Age',
            5:'Grade',
            6:'Address',
            7:'id'
        }
    int_choice = [1,4,5,7]
    str_choice = [2,3,6]

    def __init__(self) -> None:
        self.conn = c.connect(host="localhost",username="root",password="admin@123",database="school")

        if self.conn.is_connected():
            print("connect succesfully")

        self.cursor = self.conn.cursor()
    
    def add(self):
        roll_no = int(input("Enter roll number : "))
        first_name = input("Enter firstname : ")
        last_name = input("Enter lastname : ")
        age = int(input("Enter age : "))
        grade = int(input("Enter grade : "))
        address = input("Enter address : ")
        id = int(input("Enter ID : "))

        query = f"Insert into student values({roll_no},'{first_name}','{last_name}',{age},{grade},'{address}',{id})"
        self.cursor.execute(query)
        self.conn.commit()
        print("Data entered successfully....")

    def update(self):
        choice = int(input('''select option you want to update....
                       1.roll number
                       2.First name
                       3.Last name
                       4.Age
                       5.Grade
                       6.address
                       7.id\n : '''))
        
        update_value = input(f"Enter updated {self.my_dict[choice]} value : ")
        reference = int(input("Enter reference column Number : "))
        reference_val = input("Enter reference value:")

        if choice in self.int_choice:
            query = f"""
            UPDATE student 
            SET {self.my_dict[choice]} = {int(update_value)}
            WHERE {self.my_dict[reference]} = {int(reference_val)}
            """
            self.cursor.execute(query)
            self.conn.commit()
            print("Data updated successfully")

        elif choice in self.str_choice:
            query = f"""
            UPDATE student 
            SET {self.my_dict[choice]} = '{update_value}'
            WHERE {self.my_dict[reference]} = '{reference_val}'
            """
            self.cursor.execute(query)
            self.conn.commit()
            print("Data updated successfully")

        else:
            print("Wrong choice entered..")
    
    def show(self):
        query = "SELECT * FROM student"
        self.cursor.execute(query)
        records = self.cursor.fetchall()

        print("------ Student Records ------")
        for row in records:
            print(row)
        print("-----------------------------")

    def delete(self):
        choice = int(input('''Delete by:
        1.Roll number
        2.First name
        3.Last name
        4.Age
        5.Grade
        6.Address
        7.ID
        Enter choice: '''))

        value = input("Enter value to delete: ")

        if choice in self.int_choice:
            query = f"DELETE FROM student WHERE {self.my_dict[choice]} = {int(value)}"
            self.cursor.execute(query)
            self.conn.commit()
            print("Record deleted successfully.")

        elif choice in self.str_choice:
            query = f"DELETE FROM student WHERE {self.my_dict[choice]} = '{value}'"
            self.cursor.execute(query)
            self.conn.commit()
            print("Record deleted successfully.")

        else:
            print("Wrong choice entered..")
        

s1 = Student()
# s1.add()
s1.update()
# s1.show()
# s1.delete()