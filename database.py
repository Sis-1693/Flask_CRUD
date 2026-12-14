import mysql.connector


# Student Class
class Student:

    # Constructor
    def __init__(self):

        self.con = mysql.connector.connect(

            host="localhost",

            user="root",

            password="1234",

            database="flask_crud"

        )

        self.cursor = self.con.cursor(dictionary=True)

        print("Database Connected Successfully!")


    # CREATE - Insert Student
    def insert_student(self, name, email, course):

        query = """
        INSERT INTO students(name, email, course)
        VALUES(%s, %s, %s)
        """

        self.cursor.execute(
            query,
            (name, email, course)
        )

        self.con.commit()


    # READ - Display All Students
    def get_students(self):

        query = "SELECT * FROM students"

        self.cursor.execute(query)

        return self.cursor.fetchall()


    # READ - Display Single Student
    def get_student(self, id):

        query = "SELECT * FROM students WHERE id=%s"

        self.cursor.execute(query, (id,))

        return self.cursor.fetchone()


    # UPDATE - Update Student
    def update_student(self, id, name, email, course):

        query = """
        UPDATE students
        SET name=%s, email=%s, course=%s
        WHERE id=%s
        """

        self.cursor.execute(

            query,

            (name, email, course, id)

        )

        self.con.commit()


    # DELETE - Delete Student
    def delete_student(self, id):

        query = "DELETE FROM students WHERE id=%s"

        self.cursor.execute(query, (id,))

        self.con.commit()


    # Close Database Connection
    def close(self):

        self.cursor.close()

        self.con.close()