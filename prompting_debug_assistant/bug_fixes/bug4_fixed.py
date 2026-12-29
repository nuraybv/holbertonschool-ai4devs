def get_user_age(users, name):
    """Return the age of the user with the given name, or None."""
    return users.get(name)


def main():
    users = {"alice": 30, "bob": 25}
    print(get_user_age(users, "alice"))
    print(get_user_age(users, "bob"))
    print(get_user_age(users, "carol"))
    age = get_user_age(users, "alice")
    print(f"Next year: {age + 1}")


if __name__ == "__main__":
    main()
