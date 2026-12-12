import datetime


def log(string):
    line = "{} {}".format((), string)
    print(line)

    with open("bypass_utility.log", "a") as out:
        out.write(line + "\n")
