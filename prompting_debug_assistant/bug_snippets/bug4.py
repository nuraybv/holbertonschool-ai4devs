def get_user_age(users, name):
    """Return the age of the user with the given name."""
    return users[name]


def main():
    users = {"alice": 30, "bob": 25}
    print(get_user_age(users, "alice"))
    print(get_user_age(users, "bob"))
    print(get_user_age(users, "carol"))
    age = get_user_age(users, "alice")
    print("Next year: " + (age + 1))


if __name__ == "__main__":
    main()
