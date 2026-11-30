
def get_student_details(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email
    }

if __name__ == "__main__":
    name = input("Enter Name: ")
    usn = input("Enter USN: ")
    college = input("Enter College: ")
    city = input("Enter City: ")
    email = input("Enter Email: ")
    print(get_student_details(name, usn, college, city, email))
