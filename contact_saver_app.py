import mysql.connector

#mysql connection 
mysql_Connector =mysql.connector.connect(
    host="localhost",
    user="root",
    password="@Ilovemyjob1",
    database="contact"
)

#creating cursor object 
cursor = mysql_Connector.cursor()
 

# Validating Mobile Number
def valid_mobile(mobile):
    return str(mobile).isdigit() and len(str(mobile)) == 10

def insert(name, mobile_Number, Email_id):
        if not valid_mobile(mobile_Number):
            print("Invalid mobile number. Must be 10 digits.")
            return
        
        # Handle DataBase connection errors
        try:
                cursor.execute("INSERT INTO contact (person_name, mobile_number, email_id) VALUES (%s, %s, %s)", (name, mobile_Number, Email_id))
                mysql_Connector.commit()
                print("Contact is Saved Successfully..!")
        except mysql.connector.errors.DatabaseError as err:
            print("Invalid Data. Try Again")

# Display All the Contacts from the database
def display():
    print("============Contact List============")
    cursor.execute("SELECT * FROM contact")
    contacts = cursor.fetchall()
    if not contacts:
        print("No Contacts Found")
    for row in contacts:
        id = row[0]
        name = row[1]
        Mobile = row[2]
        Email = row[3]
        print(f"User_Id     : {id}")
        print(f"User Name   : {name}")
        print(f"Mobile      : {Mobile}")
        print(f"Email       : {Email}")
        print("-" * 40)


# Search Contact By using "Name"
def search_name(name):
        cursor.execute("SELECT * FROM contact WHERE person_name = %s", (name,))
        contacts = cursor.fetchall()
        if not contacts:
                print("No Contacts Found")
        for row in contacts:
                id = row[0]
                name = row[1]
                Mobile = row[2]
                Email = row[3]
                print(f"User_Id     : {id}")
                print(f"User Name   : {name}")
                print(f"Mobile      : {Mobile}")
                print(f"Email       : {Email}")
                print("-" * 40)

# Search Contact By using "Mobile"
def search_mobile(mobile):
        if not valid_mobile(mobile):
                print("Invalid mobile number. Must be 10 digits.")
                return
        cursor.execute("SELECT * FROM contact WHERE mobile_number = %s", (mobile,))
        contacts = cursor.fetchall()
        if not contacts:
                print("No Contacts Found")
        for row in contacts:
                id = row[0]
                name = row[1]
                Mobile = row[2]
                Email = row[3]
                print(f"User_Id     : {id}")
                print(f"User Name   : {name}")
                print(f"Mobile      : {Mobile}")
                print(f"Email       : {Email}")
                print("-" * 40)

def update_contact(id,name):
        cursor.execute("UPDATE contact SET  person_name = %s WHERE person_id = %s", (name,id))
        mysql_Connector.commit()

def delete(id):
        cursor.execute("DELETE FROM contact WHERE person_id = %s", (id,))
        mysql_Connector.commit()
        

while True:
    print("1.insert a new contact\n 2. view all contacts\n 3. search contact\n 4. update contact\n 5. delete contact\n 6. exit")
    user_choice = int(input("Enter your choice: "))
   

    match user_choice:
        case 1:
            name = input("Enter contact name: ")
            phone_number = int(input("Enter contact phone_number: "))
            email_id = input("Enter contact email_id: ")
            insert(name, phone_number, email_id)
        case 2:
               display()
        case 3:
              print("1.search by name\n 2. search by using mobile")
              choice = int(input("enter your mode of search"))
              match choice:
                   case 1:
                        name = input("enter a name")
                        search_name(name)

                   case 2:
                        mobile_number=int(input("enter mobile number"))
                        search_mobile(mobile_number)

        case 4:
              id= int(input("enter the id to update contact"))
              name = input("Enter new contact name to update: ")
              update_contact(id,name)
              print("Contact updated successfully.")

        case 5:
              id=int( input("enter the id to delete contact"))
              delete(id)
              print("Contact deleted successfully.")

        case 6: 
                # Close the connections
                cursor.close()
                mysql_Connector.close()
                print("You are Exited")
                break

        case _:
            print("XXX  ---Choose valid Option---  XXX")
            