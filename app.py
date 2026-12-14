from flask import Flask, render_template, request, redirect, url_for, flash

from database import Student


app = Flask(__name__)

app.secret_key = "my-secret-key"


# READ - Display All Students
@app.route('/')
def index():

    obj = Student()

    try:

        students = obj.get_students()

        return render_template(
            "index.html",
            students=students
        )

    finally:

        obj.close()


# CREATE - Add Student
@app.route('/add', methods=['GET', 'POST'])
def add():

    if request.method == 'POST':

        name = request.form['name']

        email = request.form['email']

        course = request.form['course']

        obj = Student()

        try:

            obj.insert_student(name, email, course)

            flash("Student Added Successfully!", "success")

        finally:

            obj.close()

        return redirect(url_for('index'))

    return render_template("add.html")


# UPDATE - Edit Student
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    obj = Student()

    try:

        student = obj.get_student(id)

        if student is None:

            return "Student Not Found", 404

        if request.method == 'POST':

            name = request.form['name']

            email = request.form['email']

            course = request.form['course']

            obj.update_student(
                id,
                name,
                email,
                course
            )

            flash("Student Updated Successfully!", "success")

            return redirect(url_for('index'))

        return render_template(
            "edit.html",
            student=student
        )

    finally:

        obj.close()


# DELETE - Delete Student
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):

    obj = Student()

    try:

        obj.delete_student(id)

        flash("Student Deleted Successfully!", "success")

    finally:

        obj.close()

    return redirect(url_for('index'))


# Run Flask Application
if __name__ == '__main__':

    app.run(debug=True)