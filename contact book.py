contacts = {
        "omar" : "01022665511",
        "ahmed" : "01234567890",
        "abdo" : "0155231123"
}




search = input("Enter a name: ")

if search in contacts:
    print(contacts[search])
else:
    print("that phone number was not found.")


