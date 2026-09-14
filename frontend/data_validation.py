def data_valid(username,password):
    if not username:
        return "Username cannot be empty!! Please try again!!"
    elif not password:
        return "Password cannot be empty!! Please try again!!" 
    else:
        return "Valid"
    