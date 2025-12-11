contacts=[]
def add_contact():
    name=input("Hey buddy ! What's ur name? :")
    phone=input("can I get ur ph. number ? : ")
    email=input("and ur email id ? : ")
    contact={"name":name,"phone":phone,"email":email}
    contacts.append(contact)
    print("Contact added successfully!")
def search_contact():
        target=input("Enter the person's name to be searched in the universe : ") 
        for c in contacts:
            if c["name"]==target:
                print("contact found : ",c)
                return
            print ("Contact not found in the universe.")
def show_all():
                if not  contacts:
                    print("No contacts available in the universe.")
                    return
                for c in contacts:
                    print(c)
def main ():
                        while True:
                            print("1.Add")
                            print("2.Search")
                            print("3.Show All")
                            print("4.Exit")
                            choice=input("Choose an option (1-4): ")
                            if choice == '1':
                                add_contact()
                            elif choice == '2':
                                search_contact()
                            elif choice == '3':
                                show_all()
                            else:
                                break
main() 