
def get_student_details(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city
    }

if __name__ == "__main__":
    name = input("Enter Name: ")
    usn = input("Enter USN: ")
    college = input("Enter College: ")
    city = input("Enter City: ")
    print(get_student_details(name, usn, college, city))
