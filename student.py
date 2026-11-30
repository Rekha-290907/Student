import sys

def get_student_details(name, usn, college, city, email):
    return f"{name} {usn} {college} {city} {email}"

if __name__ == "__main__":
    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]
    email = sys.argv[5]
    print(get_student_details(name, usn, college, city, email))
