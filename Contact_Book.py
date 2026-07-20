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
#
#
# ------------------------------------------------
#     Program structure
# ------------------------------------------------
#    Main 
#       USR_menu()
#           - ADD_contact(ContactBook):
#                   -Arg: {ContactBook}
#                   -Return
#                           - True: if successful add
#                           - False: if entry already existed
#
#           - VIEW_contacts(ContactBook):
#                   -Arg: {ContactBook}
#                   -Return
#                           - True: if successful displayed contacts
#                           - False: if Contact Book is empty
#
#           - SEARCH_contact(ContactBook):
#                   -Arg: {ContactBook}
#                   -Return (None)  # can be added later for more error checking
#                          
#           - DELETE_contact(ContactBook):
#                   -Arg: {ContactBook}
#                   -Return (None)  # can be added later for more error checking
#
#           - Exit program

#
#
# ------------------------------------------------
#     Challenges
# ------------------------------------------------
# 1. figuring out how to count the number of digis in the interger that enter for phone number
# 2. figuring out how to Check to see if any numbers were entered in  the USER_name string
# 2. refrshing the menu display after a correct entry was entered to that the next prompt came after the menu

#              


#ContactBook = {}
ContactBook = {"Ty":"6175551212", "Greg":"617555888", "John":"8885551212"}


#
# SEARCH_contact(ContactBook): This function search for  user in contact book dictionary
#
# 3. Search for a Contact: Ask the user for a name (or part of a name) to search. 
#    Display any contacts that match (this can be an exact match or, for an extra challenge, 
#    allow partial matches). If no match is found, inform the user.
#
#
def SEARCH_contact(ContactBook):
    USR_name  = input ("please enter name: ")

    # Add logic for identify exact match or partial match

    if USR_name in ContactBook:
        print("\nA record has been found for", USR_name, "->", ContactBook[USR_name])
    else:
        print(USR_name, "is not in dictionary")
         

#
# DELETE_contact(ContactBook): This function deletes a contact in contact book dictionary 
#      based on the contact's name
#
#  4. Delete a Contact: Ask the user for the name of the contact to delete. 
#      If the contact exists, remove it from the list and confirm deletion. 
#      If it doesn’t exist, print a message stating so.
#     
def DELETE_contact(ContactBook):
    USR_name = input ("DELETE CONTACT: please enter name to delete >> ")
#   
    if USR_name in ContactBook:
        del ContactBook [USR_name]
        print(USR_name, "has been removed form the Contact Book")
    else:
        print(USR_name, "is not in dictionary")
    


#
# ADD_contact(ContactBook): This function adds a new contact (Namen and Phone#) to the Contact Book dictionary
#
#    1.Add a New Contact: Prompt the user for a name and phone number. 
#      Store this contact in the contact list (or dictionary). 
#      Ensure that a name can only exist once (if the user tries to add a name that 
#      already exists, print a message and do not duplicate the entry).
#
def ADD_contact(ContactBook):
    VALID_name = False
    VALID_phone = False
#
# Verify that a valid string without numbers was entered
# 
    while not VALID_name: 
        USR_name  = input ("please enter name: ")

        # Check to see if any number were in the USER_name string
        if any(ch.isdigit() for ch in USR_name):  
            print("    Invalid: Name contained a number. please enter a valid name")
        else:
            VALID_name = True

#
# Verify that valid 10 digit interger for the phone number was entered
#
    while not VALID_phone:
        
        try:
            USR_phone = int(input ("please enter phone: "))  # Validate phone is a number     
        except ValueError:
            print("    ValueError: Invalid phone number was entered, please enter a valid number")
            VALID_phone = False
            continue
        
    # to get the length of an interger, you have to conver the interger to a string
        print (USR_phone, " - Length: ", len(str(USR_phone)))     
        if len(str(USR_phone)) == 10:
            VALID_phone = True
        else:
            print("   Length Error: Invalid phone number was entered, please enter a valid number")
            VALID_phone = False

    
#
# Verify that USER_name was not already in the contactbook before updating
#
    if USR_name in ContactBook:
        print(USR_name, "->", ContactBook[USR_name])
        print(USR_name, "already in ContactBook...")
        return False
    else:
        print(USR_name,"-", USR_phone, "Not in ContactBook...   Adding Contact")
        ContactBook [USR_name] = USR_phone
        print ("\n Contact", USR_name, "has been added", ContactBook)
        return True
    


# # 
# VIEW_contacts(ContactBook): This function disple a list of users in the contact book dictionary
#
#       View All Contacts: Display a list of all contacts currently stored, showing each contact’s name 
#       and phone number.  If there are no contacts, print a message saying the contact list is empty.
#
def VIEW_contacts(ContactBook):
    if not ContactBook:
        print ("\nContact Book is empty")
        return False

# a function to sort dictionary can be added latter here

# cycle through the dictionary list and display each entry
    for USR_name in ContactBook:
          if USR_name in ContactBook:
            print(USR_name, "->", ContactBook[USR_name])
          else:
              print(USR_name, "is not in dictionary")

    return True



#
# # USR_menu(): This function is the main menu for the contact book. It provide the end users with optio
#    to interact with the Contact Book
#
# Contact Book Menu:
# 1. Add New Contact
# 2. View All Contacts
# 3. Search Contact
# 4. Delete Contact
# 5. Exit
# Enter your choice (1-5):
#
def USR_menu():
    MENU_selection = 0
    CONT_display_Menu = True
    VALID_Selection = False     # Assume End_user will enter an incorrect selection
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
        |
        | Enter your choice (1-5):
        +================================+
        """)
    #
    # Verify that valid menu Selection was entered
    #
        while not VALID_Selection:
            
            try:
                MENU_selection = (int(input("Enter your choice (1-5): ")))  
                #
            # Run function associated with the end user's choice
            #
                if MENU_selection == 1:
                    ADD_contact(ContactBook)
                    break   # The break after these success function call, cause the menu to be redisplayed
                elif MENU_selection == 2:
                    VIEW_contacts(ContactBook)
                    break
                elif  MENU_selection == 3:
                    SEARCH_contact(ContactBook)
                    break
                elif  MENU_selection == 4:
                    DELETE_contact (ContactBook)
                    break
                elif  MENU_selection == 5:
                    print("Thank you for using the Contact Book")
                    CONT_display_Menu = False
                    break
                else:
                    print("    [", MENU_selection, "]Invalid menu selection, Enter a number between [1-5]>")
                   
            except ValueError:
                print("    Invalid non numeric selection, Enter an interger between [1-5]>")
                        



# ---------------------------------------
#       Main Body of the Contact Book
# ---------------------------------------
#
DISPLAY_Menu = True

while DISPLAY_Menu:
    DISPLAY_Menu = USR_menu()





#print ("\n Main: ", ContactBook)

