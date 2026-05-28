import datetime
def t():
    if datetime.datetime.now().hour < 12:
        return "Good Morning Sir!!"
    elif datetime.datetime.now().hour < 16:
        return "Good Afternoon Sir!!"
    elif datetime.datetime.now().hour < 20:
        return "Good Evening Sir!!"
    else:
        return "Good Night Sir!!"


if __name__ == "__main__":
    print(t())