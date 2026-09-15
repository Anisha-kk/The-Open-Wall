def data_valid(username,password,email="abcd@xxx.com"):
    if not username:
        return "Username cannot be empty!! Please try again!!"
    elif not password:
        return "Password cannot be empty!! Please try again!!" 
    elif not email:
        return "Email cannot be empty!! Please try again!!" 
    else:
        return "Valid"
    