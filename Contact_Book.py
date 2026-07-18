# Contact Book Application
#
# You will develop a simple Contact Book console application. 
# This project integrates topics from Modules 1-4, including input/output, data types, 
# conditionals, loops, functions, data structures (lists/dictionaries), and 
# exception handling. The Contact Book allows a user to store, view, search, and 
# delete contact entries. Each contact will have a name and phone number (you can also 
# include email or address optionally). The program will provide a menu for the user to 
# choose actions.
#
# Your Contact Book application should support the following features:

# 1.Add a New Contact: Prompt the user for a name and phone number. 
#      Store this contact in the contact list (or dictionary). 
#      Ensure that a name can only exist once (if the user tries to add a name that 
#      already exists, print a message and do not duplicate the entry).
# 2.View All Contacts: Display a list of all contacts currently stored, showing each contact’s name and phone number. 
#      If there are no contacts, print a message saying the contact list is empty.
# 3. Search for a Contact: Ask the user for a name (or part of a name) to search. Display any contacts that match 
# (this can be an exact match or, for an extra challenge, allow partial matches). If no match is found, inform the user.
# 4. Delete a Contact: Ask the user for the name of the contact to delete. If the contact exists, remove it from the list and confirm deletion. If it doesn’t exist, print a message stating so.
# 5. Exit: Exit the program.


# ContactBook = {}
ContactBook = {"Ty":"6175551212", "Greg":"617555888", "John":"8885551212"}

#
#. This function check to see if a ENDUSER is already in the contact book
#
# def CHECK_dup_contacts (USR_name):
#     for USR_name in ContactBook
#         if USR_name 
     
#
# # TThis function search for  user in contact book dictionary
#
# 3. Search for a Contact: Ask the user for a name (or part of a name) to search. Display any contacts that match 
# (this can be an exact match or, for an extra challenge, allow partial matches). If no match is found, inform the user.
#
#
def SEARCH_contact(ContactBook):
    USR_name  = input ("please enter name: ")
    if USR_name in ContactBook:
        print(USR_name, "->", ContactBook[USR_name])
    else:
        print(USR_name, "is not in dictionary")
         

#
# TThis function deletes a user in contact book dictionary
#     
def DELETE_contact (ContactBook):
    USR_name  = input ("please enter name: ")
#   
    if USR_name in ContactBook:
        del ContactBook [USR_name]
        print(USR_name, "->", ContactBook[USR_name])
    else:
        print(USR_name, "is not in dictionary")
    

#
# # This function adds use to contact book dictionary
#
#    1.Add a New Contact: Prompt the user for a name and phone number. 
#      Store this contact in the contact list (or dictionary). 
#      Ensure that a name can only exist once (if the user tries to add a name that 
#      already exists, print a message and do not duplicate the entry).
#
def ADD_contact (ContactBook):
    USR_name  = input ("please enter name: ")
    USR_Phone = input ("please enter phone: ")
      
    if USR_name in ContactBook:
        print(USR_name, "->", ContactBook[USR_name])
        print(USR_name, "already in ContactBook...")
        return False
    else:
        print(USR_name, "Not in ComtactBook...   Adding Contact")
        ContactBook [USR_name] = USR_Phone
        print ("\n Contact", USR_name, "has been added", ContactBook)
        return True
    
    
# # This function adds use to contact book dictionary
#
# View All Contacts: Display a list of all contacts currently stored, showing each contact’s name and phone number. 
# #     If there are no contacts, print a message saying the contact list is empty.
#
def VIEW_contacts(ContactBook):
    for USR_name in ContactBook:
          if USR_name in ContactBook:
            print(USR_name, "->", ContactBook[USR_name])
          else:
              print(USR_name, "is not in dictionary")



#
# # This function is the main menu for the contact book 
#
# Contact Book Menu:
# 1. Add New Contact
# 2. View All Contacts
# 3. Search Contact
# 4. Delete Contact
# 5. Exit
# Enter your choice (1-5):
#

CONT_display_Menu = True
def USR_menu():
    MENU_selection = 0
#
while CONT_display_Menu:

    print(
    """
    +================================+
    | Contact Book Menu:
    |
    | 1. Add New Contact
    | 2. View All Contacts
    | 3. Search Contact
    | 4. Delete Contact
    | 5. Exit
    | Enter your choice (1-5):
    +================================+
    """)


    MENU_selection = (int)(input("Enter your choice (1-5): "))

    if MENU_selection == 1:
        ADD_contact(ContactBook)
        # continue
    elif MENU_selection  == 2:
        VIEW_contacts(ContactBook)
    elif  MENU_selection  == 3:
        SEARCH_contact(ContactBook)
    elif  MENU_selection  == 4:
        print("Option 4 Delete")
        DELETE_contact (ContactBook):,
    elif  MENU_selection  == 5:
        print("Thank you for using the Contact Book")
        CONT_display_Menu = False
    else:
        print("Invald grade was entered")
        break




# ---------------------------------------
#       Main Body of the ContsctBook
# ---------------------------------------
#
DISPLAY_Menu = True

while DISPLAY_Menu:
    DISPLAY_Menu = USR_menu()





#print ("\n Main: ", ContactBook)

