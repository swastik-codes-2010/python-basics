contacts=[]
def add_contact():
    name=input("Hey buddy ! What's ur name? :")
    phone=input("can I get ur ph. number ? : ")
    email=input("and ur email id ? : ")
    contact={"name":name,"phone":phone,"email":email}
    contacts.append(contact)
    print("Contact added successfully!")
def search_contact():
    target = input("Enter the person's name to be searched in the universe: ")
    for c in contacts:
        if c["name"] == target:
            print("contact found:", c)
            return
    print("Contact not found in the universe.")
def show_all():
    if not contacts:
        print("No contacts available in the universe.")
        return
    for c in contacts:
        print(c)
def edit_contact():
    target = input("Enter the person's name to be edited in the universe: ")
    for c in contacts:
        if c["name"] == target:
            name=input("Enter new name: ")
            phone=input("Enter new phone number: ")
            email=input("Enter new email id: ")
            c["name"]=name
            c["phone"]=phone
            c["email"]=email
            print("Contact updated successfully!")
            return
    print("Contact not found in the universe.")
def delete_contact():
    target = input("Enter the person's name to be deleted from the universe: ")
    for i, c in enumerate(contacts):
        if c["name"] == target:
            del contacts[i]
            print("Contact deleted successfully!")
            return
    print("Contact not found in the universe.")
def main():
    while True:
        print("1.Add")
        print("2.Search")
        print("3.Show All")
        print("4.Edit")
        print("5.Delete")
        print("6.Exit")
        choice=input("Choose an option (1-6): ")
        if choice == '1':
            add_contact()
        elif choice == '2':
            search_contact()
        elif choice == '3':
            show_all()
        elif choice == '4':
            edit_contact()
        elif choice == '5':
            delete_contact()
        else:
            break
main() 