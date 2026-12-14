import streamlit as st
import pickle

open("BusinessOwners.dat", "ab").close()
open("Users.dat", "ab").close()

# Fufilling ORDERS AND SETTING UP CONNECTIONS!!!

TEST = [{"Business Name": "Tom's Diner", "Products": {"Apple Pie": 2.99, "Eggs and Bacon": 6.99},
         "Description": "A cozy diner located in Siloam Springs Arkansas. Located at 123456 South 1st Street."},
        {"Business Name": "Dave's Hardware", "Products": {"Screws": 1.99, "Screwdriver": 8.99},
         "Description": "A professional hardware store located in Siloam Springs Arkansas. Located at 253732 North Howard Way."}]
# {"Business Name": "Tom's Diner", "Products": {"Apple Pie": 2.99, "Eggs and Bacon": 6.99}, "Description": "A cozy diner located in Siloam Springs Arkansas. Located at 123456 South 1st Street."}
st.set_page_config(
    page_title="Login",
    layout="centered",
)

if "screen" not in st.session_state:
    st.session_state.screen = "welcome"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "account" not in st.session_state:
    st.session_state.account = None

if "role" not in st.session_state:
    st.session_state.role = None

RLU = []
RLBO = []
RLADMIN = []
RCU = []


class User:
    def __init__(self):
        self.Username = ""
        self.Name = ""
        self.Password = ""
        self.Cart = []
        self.Orders = []
        self.Info = {}
        self.FufilledOrders = []

    def Create_New_user(self, UName, Pass, UsrName):
        self.Username = UName
        self.Name = UsrName
        self.Password = Pass
        self.Cart = []
        self.Orders = []
        self.Info = {"User": self.Username, "Name": self.Name, "Password": self.Password,
                     "Cart": self.Cart, "Orders": self.Orders, "Fufilled Orders": self.FufilledOrders}


class BusinessOwner:
    def __init__(self):
        self.Username = ""
        self.Name = ""
        self.Password = ""
        self.Cart = []
        self.Business = ""
        self.Products = []
        self.Orders = []
        self.BInfo = {}

    def Create_New_businessO(self, UName, Pass, UsrName, BusinessName):
        self.Username = UName
        self.Name = UsrName
        self.Password = Pass
        self.Business = BusinessName
        self.Cart = []
        self.Products = []
        self.Orders = []
        self.BInfo = {"User": self.Username, "Name": self.Name, "Password": self.Password, "Cart": self.Cart,
                      "Business": self.Business, "Products": self.Products,
                      "Orders": self.Orders, "Order Fufill": []}


class Admin:
    def __init__(self):
        self.Username = ""
        self.Name = ""
        self.Cart = ""

    def Create_New_Admin(self, UName, Pass, UsrName):
        self.Username = UName
        self.Name = UsrName
        self.Password = Pass
        self.Cart = []


class Product:
    def __init__(self):
        self.ProductID = 0
        self.Name = ""
        self.Description = ""
        self.Price = 0.00
        self.Quantity = 0

    def Edit_Product(self):
        self.Name = ""
        self.Description = ""
        self.Price = 0.00
        self.Quantity = 0

    def Delete_Product(self):
        return self.ProductID

        # class Order:
        #   def __init__(self):
        self.OrderID = 0
        self.Customer = ""
        self.Business = ""
        self.Items = ""

        self.Total = sum(
            item["Price"] * item["Quantity"]
            for item in Items
        )

        self.Status = "Pending"

        # def Update_Status(self):
        self.Status = NewStatus


try:
    File3 = open("Users.dat", "rb")
    while True:
        try:
            data = pickle.load(File3)

            RLU.append(data)
        except(EOFError):
            break
    File3.close()
except(FileNotFoundError):
    print("")
    print("WARNING! ''Users.dat'' not found!")

try:
    File6 = open("BusinessOwners.dat", "rb")
    while True:
        try:
            data = pickle.load(File6)
            # print(data.USR)
            RLBO.append(data)
        except(EOFError):
            break
    File6.close()
except(FileNotFoundError):
    print("")
    print("WARNING! ''BusinessOwners.dat'' not found!")

AD = {"PHammel": {"Name": "Payton Hammel", "Password": "1010", "Cart": []},
      "BEthier": {"Name": "Brian Ethier", "Password": "1100", "Cart": []}}  # Dictonary of Admins
for username, admin in AD.items():
    admin["User"] = username
    RLADMIN.append(admin)

CU = ""  # Current User's name
BN = ""  # Current Business's name
CWU = []

#st.write(f" {RLU} ")
#st.write(f"{RLBO}")


def LoginScr(username, password):
    global CU, BN

    if len(RLU) > 0 or len(RLBO) > 0 or len(RLADMIN) > 0:
        for i in range(len(RLU)):
            if username == RLU[i]['User']:
                if password == RLU[i]["Password"]:
                    CU = RLU[i]['Name']
                    CWU = RLU[i]
                    print(CWU)
                    BN = ""

                    st.success("Login Successful")
                    st.write(f"Welcome, {CU}!")

                    st.session_state.account = RLU[i]
                    st.session_state.role = "Customer"
                    st.session_state.logged_in = True

                    return True

        for d in range(len(RLBO)):
            if username == RLBO[d]['User']:
                if password == RLBO[d]["Password"]:
                    CU = RLBO[d]['Name']
                    BN = RLBO[d]['Business']

                    st.success("Login Successful")
                    st.write(f"Welcome, {CU}!")
                    st.write(f"Business: {BN}")

                    st.session_state.account = RLBO[d]
                    st.session_state.role = "Business Owner"
                    st.session_state.logged_in = True

                    return True

        for k in range(len(RLADMIN)):
            if username == RLADMIN[k]['User']:
                if password == RLADMIN[k]["Password"]:
                    CU = RLADMIN[k]['Name']
                    # BN = ADMIN[k]['Business']
                    st.success("Login Successful")
                    st.write(f"Welcome, {CU}!")

                    st.session_state.account = RLADMIN[k]
                    st.session_state.role = "Admin"
                    st.session_state.logged_in = True

                    return True

    st.error("Login Failed")
    #st.write("Invalid username or password.")

    return False


def SignUp(username, password, full_name):
    if not username or not password or not full_name:
        st.error("Please fill out all fields")
        return

    if len(RLU) > 0 or len(RLBO) > 0 or len(RLADMIN) > 0:
        for i in range(len(RLU)):
            if username == RLU[i]['User']:
                st.error("That username already exists, please choose another one.")
                return
        for d in range(len(RLBO)):
            if username == RLBO[d]['User']:
                st.error("That username already exists, please choose another one.")
                return

    NUser = User()
    NUser.Create_New_user(username, password, full_name)
    file1 = open("Users.dat", "ab")
    pickle.dump(NUser.Info, file1)
    RLU.append(NUser.Info)
    file1.close()

    st.success("Account created successfully!")
    st.write(f"Welcome, {full_name}!")
    st.info("You can now return to Login Screen and log in.")


def BusinessSignUp(username, password, full_name, business_name):
    username = username.strip()
    password = password.strip()
    full_name = full_name.strip()
    business_name = business_name.strip()

    if not username or not password or not full_name or not business_name:
        st.error("Please fill out all fields.")
        return False

    # Check customer usernames
    for user in RLU:
        if username == user["User"]:
            st.error("That username already exists.")
            return False

    # Check business owner usernames
    for business in RLBO:
        if username == business["User"]:
            st.error("That username already exists.")
            return False

    # Check admin usernames
    for admin in RLADMIN:
        if username == admin["User"]:
            st.error("That username already exists.")
            return False

    # Create the business owner
    NBusinessO = BusinessOwner()

    NBusinessO.Create_New_businessO(
        username,
        password,
        full_name,
        business_name
    )

    # Save the business owner
    with open("BusinessOwners.dat", "ab") as file2:
        pickle.dump(NBusinessO.BInfo, file2)

    # Add business owner to the current list
    RLBO.append(NBusinessO.BInfo)

    st.success("Business account created successfully!")
    st.write(f"Welcome, {full_name}!")
    st.write(f"Business: {business_name}")
    st.info("You can now return to Login and log in.")

    return True


def Save_Business_Owners():
    with open("BusinessOwners.dat", "wb") as file:
        for business in RLBO:
            pickle.dump(business, file)

    return True


def Save_Users():
    with open("Users.dat", "wb") as file:
        for user in RLU:
            pickle.dump(user, file)

    return True


def Customer_Statistics(account):

    orders = account.get("Orders", [])

    total_spent = 0
    total_products = 0
    businesses = []

    for order in orders:
        for item in order:

            # item = [Business, Product, Price]
            total_spent += float(item[2])
            total_products += 1

            if item[0] not in businesses:
                businesses.append(item[0])

    return {
        "Money Spent": round(total_spent, 2),
        "Orders Sent": len(orders),
        "Businesses Purchased From": len(businesses),
        "Products Purchased": total_products
    }

def Business_Statistics(account):

    orders = account.get("Order Fufill", [])

    total_received = 0
    customers = []

    for order in orders:
        for item in order:

            # item = [Customer, Product, Price]
            total_received += float(item[2])

            if item[0] not in customers:
                customers.append(item[0])

    return {
        "Total Orders": len(orders),
        "Unique Customers": len(customers),
        "Money Received": round(total_received, 2)
    }

def Admin_Statistics():

    total_products = 0
    total_orders = 0
    total_revenue = 0
    customers = []

    for business in RLBO:

        total_products += len(business.get("Products", []))

        orders = business.get("Order Fufill", [])

        total_orders += len(orders)

        for order in orders:
            for item in order:

                total_revenue += float(item[2])

                if item[0] not in customers:
                    customers.append(item[0])

    return {
        "Total Customers": len(RLU),
        "Total Businesses": len(RLBO),
        "Total Admins": len(RLADMIN),
        "Total Products": total_products,
        "Total Orders": total_orders,
        "Total Revenue": round(total_revenue, 2),
        "Unique Customers": len(customers)
    }

def Dashboard():
    account = st.session_state.account  # jsmith, bethier, etc
    role = st.session_state.role  # Admin, Business, Customer

    st.sidebar.title("Local-E Market")
    st.sidebar.write("Dashboard")

    if role == "Customer":

        options = [
            "Home",
            "Browse Businesses",
            "Shopping Cart",
            "My Orders",
            "User Statistics",
            "Profile"
        ]

    elif role == "Business Owner":

        options = [
            "Home",
            "Manage Products",
            "View Incoming Orders",
            "Business Statistics",
            "Profile"
        ]

    elif role == "Admin":

        options = [
            "Home",
            "Manage Products",
            "View Incoming Orders",
            "Customer Management",
            "Business Management",
            "App Statistics"
        ]

    selection = st.sidebar.radio(
        "Navigation",
        options)

    if selection == "Home":

        st.subheader("Dashboard Overview")
        st.write(f"Welcome back, {account['Name']}!")
        # st.write(f"{account['User']}")
        col1, col2, col3 = st.columns(3)

        if role == "Customer":

            with col1:
                st.metric(
                    "Total Orders",
                    len(account.get("Orders", []))
                )

            with col2:
                st.metric(
                    "Cart Items",
                    len(account.get("Cart", []))
                )

            with col3:
                st.metric("Account Type", role)

        elif role == "Business Owner":

            with col1:
                st.metric(
                    "Products",
                    len(account.get("Products", []))
                )

            with col2:
                st.metric(
                    "Orders",
                    len(account.get("Orders", []))
                )

            with col3:
                st.metric("Account Type", role)

        elif role == "Admin":

            with col1:
                st.metric("Customers", len(RLU))

            with col2:
                st.metric("Businesses", len(RLBO))

            with col3:
                st.metric("Administrators", len(RLADMIN))

    if selection == "Browse Businesses":

        st.title("Local Businesses")

        # Combine sample businesses and registered businesses
        ALL_BUSINESSES = []

        for business in TEST:
            ALL_BUSINESSES.append({
                "Business Name": business["Business Name"],
                "Description": business["Description"],
                "Products": [
                    {
                        "Name": name,
                        "Price": price,
                        "Description": "",
                        "Home_Business": business["Business Name"]
                    }
                    for name, price in business["Products"].items()
                ]
            })

        for business in RLBO:
            ALL_BUSINESSES.append({
                "Business Name": business["Business"],
                "Description": f"Owned by {business['Name']}",
                "Products": business["Products"]
            })

        # Display businesses
        for i, business in enumerate(ALL_BUSINESSES):

            st.divider()

            st.subheader(business["Business Name"])
            st.caption(business["Description"])
            st.badge("NEW", icon="✨", color="red")

            # Open business to view products
            if st.button("Open", key=f"open_{i}"):
                st.session_state.open_business = i

            # Display products when business is opened
            if st.session_state.get("open_business") == i:

                if not business["Products"]:
                    st.info("No products available.")

                else:

                    for j, product in enumerate(business["Products"]):

                        st.write(f"**{product['Name']}**")

                        if product["Description"]:
                            st.write(product["Description"])

                        st.write(f"Price: ${product['Price']:.2f}")
                        print(business["Products"][j])

                        if st.button("Add to cart", key=f"add_{i}_{j}"):

                            account["Cart"].append([
                                product["Name"],
                                product["Price"],
                                product["Home_Business"]
                            ])

                            for user in RLU:
                                if user["User"] == account["User"]:
                                    user["Cart"] = account["Cart"]
                                    break

                            Save_Users()

                            st.success(f"{product['Name']} added to cart!")
                            st.rerun()

                        for j in range(len(RLU)):

                            if RLU[j]['Name'] == account['Name'] and RLU[j]['Password'] == account['Password']:

                                RLU[j]['Cart'] = account['Cart']

                                file9 = open("Users.dat", "wb")

                                for c in range(len(RLU)):
                                    pickle.dump(RLU[c], file9)

                                file9.close()

                        '''
                        if st.button(
                                "Add to Cart",
                                key=f"add_{i}_{j}"
                        ):
                            account["Cart"].append([
                                product["Name"],
                                product["Price"]
                            ])

                            st.success(
                                f"{product['Name']} added to cart!"
                            )
                        '''
                        # st.rerun()

                        st.write(" ")

    if selection == "Shopping Cart":
        # Displaying items in the cart---------------------------------------------------------------------
        st.title("My Cart")
        total = 0.0
        st.divider()
        st.metric("Items in cart:", len(account["Cart"]))
        b = 0
        try:
            for i in range(len(account["Cart"])):
                b += 1
                st.divider()
                st.write(str(account["Cart"][i][0]) + " $" + str(account["Cart"][i][b]))
                # Remove Item-----------------------------------------------------------------------------
                if st.button("Remove", key=f"{[i][0]}"):
                    # st.write("Confirm Deletion?")
                    account["Cart"].pop([i][0])

                    for j in range(len(RLU)):
                        if RLU[j]['Name'] == account['Name'] and RLU[j]['Password'] == account['Password']:
                            RLU[j]['Cart'] = account['Cart']
                            file13 = open("Users.dat", "wb")
                            for c in range(len(RLU)):
                                pickle.dump(RLU[c], file13)

                        file13.close()

                total += account["Cart"][i][b]
                b = 0
            st.subheader("Total:" + " $" + f"{round(total, 2)}")
            # Empty Cart---------------------------------------------------------------------------------------
            if st.button("Empty Cart"):
                account["Cart"] = []
                for h in range(len(RLU)):
                    if RLU[h]['Name'] == account['Name'] and RLU[h]['Password'] == account['Password']:
                        RLU[h]['Cart'] = account['Cart']
                        file18 = open("Users.dat", "wb")
                        for q in range(len(RLU)):
                            pickle.dump(RLU[q], file18)

                    file18.close()
            # Purchase-----------------------------------------------------------------------------------------
            if st.button("Purchase"):
                Transaction = account['Cart']

                account['Cart'] = []

                for J in range(len(RLU)):
                    if RLU[J]['Name'] == account['Name'] and RLU[J]['Password'] == account['Password']:
                        RLU[J]['Cart'] = account['Cart']
                        file66 = open("Users.dat", "wb")
                        for c in range(len(RLU)):
                            pickle.dump(RLU[c], file66)

                file66.close()

                AOB = []  # Amount of unique businesses
                Msg = []  # Order Sent to Businesses
                UMsg = []  # Order sent to Users
                for m in range(len(Transaction)):
                    if Transaction[m][2] not in AOB:
                        AOB.append(Transaction[m][2])

                # print(AOB)
                for v in range(len(AOB)):

                    for s in range(len(Transaction)):

                        if Transaction[s][2] == AOB[v]:
                            Msg.append([
                                account['User'],
                                Transaction[s][0],
                                Transaction[s][1]
                            ])

                            UMsg.append([
                                AOB[v],
                                Transaction[s][0],
                                Transaction[s][1]
                            ])
                    for n in range(len(RLBO)):
                        if RLBO[n]['Business'] == AOB[v]:
                            RLBO[n]["Order Fufill"].append(Msg)

                            file22 = open("BusinessOwners.dat", "wb")
                            for c in range(len(RLBO)):
                                pickle.dump(RLBO[c], file22)

                            file22.close()
                    for x in range(len(RLU)):
                        if RLU[x]['User'] == account['User']:
                            RLU[x]["Orders"].append(UMsg)
                            RLU[x]["Fufilled Orders"].append("False")
                            file33 = open("Users.dat", "wb")
                            for c in range(len(RLU)):
                                pickle.dump(RLU[c], file33)

                            file33.close()
                            account['Orders'] = RLU[x]["Orders"]
                            account['Fufilled Orders'] = RLU[x]["Fufilled Orders"]

                    print(AOB)
                    AOB.pop(0)
                    Msg = []
                    UMsg = []
                # st.rerun()
        except:
            st.rerun()
            pass
    if selection == "My Orders":

        st.title("My Orders")
        st.caption("Below you will see active orders for items you purchased.")
        st.divider()
        st.write(f"{account['Fufilled Orders']}")
        if len(account["Orders"]) > 0:

            for order in account["Orders"]:
                Total = 0
                st.subheader(f"Order to:  {order[0][0]}")
                if (len(order) > 1):
                    for i in range(len(order)):
                        st.write(f"Product:  {order[i][1]}")
                        st.write(f"Price:  ${order[i][2]}")
                        st.write()
                        Total += order[i][2]
                    st.write(f"**Total: ${Total}**")

                    for o in range(len(RLBO)):
                        TL1 = []
                        TL2 = []
                        Status = 0
                        if RLBO[o]['Business'] == order[0][0]:
                            
                            for v in range(len(account['Orders'][0])):
                                
                                TL1.append(order[v][1:])
                                
                            for y in range(len(RLBO[o]['Order Fufill'])):
                                
                                if RLBO[o]['Order Fufill'][y][0][0] == account['User']:
                                    
                                    for l in range(len(RLBO[o]['Order Fufill'][y])):
                                        
                                        TL2.append(RLBO[o]['Order Fufill'][y][l][1:])
                            
                            for o in range(len(RLBO)):
                                #st.write(f"{Status}")
                                if RLBO[o]['Business'] == order[0][0]:
                                    #st.write(f"{Status}")
                                    for s in range(len(account["Fufilled Orders"])):
                                        if account["Fufilled Orders"][s] == "True":
                                            Status = 2
                                            st.badge("Ready for pickup", icon="✅", color="green")
                                    #st.write(f"{TL1}")
                                    #st.write(f"{TL2}")
                                    if TL1 == TL2 and Status != 2:
                                        Status = 1
                                        st.badge("Pending...", icon="⏱", color="blue")

                                    elif Status == 0:
                                        # st.write(f"TL1: {TL1}")
                                        # st.write(f"TL2: {TL2}")
                                        # st.write(f"{RLBO[o]['Order Fufill'][y][0][0]}")
                                        st.badge("Canceled by seller", icon="🚫", color="red")
                                    
                                        
                        # TL1 = []
                        # TL2 = []
                else:
                    st.write(f"Product:  {order[0][1]}")
                    st.write(f"Price:  ${order[0][2]}")
                    st.write()
                    Total = order[0][2]
                    st.write(f"**Total: ${Total}**")
                    st.write(f"{RLBO[i][order[0][0]]}")
                    st.write(f"{order[0][0]}")
                    for o in range(len(RLBO)):
                        if RLBO[o]['User'] == order[0][0]:
                            for s in range(len(account["Fufilled Orders"])):
                                if account["Fufilled Orders"][s] == "True":
                                    Status = 2
                                    st.badge("Ready for pickup", icon="✅", color="green")
                            if TL1 == TL2 and Status != 2:
                                Status = 1
                                st.badge("Pending...", icon="⏱", color="blue")

                            elif Status == 0:
                                # st.write(f"TL1: {TL1}")
                                # st.write(f"TL2: {TL2}")
                                # st.write(f"{RLBO[o]['Order Fufill'][y][0][0]}")
                                st.badge("Canceled by seller", icon="🚫", color="red")

                st.divider()
                # st.write(f"{order}")
                if st.button("Cancel Order", key=f"{order}"):
                    st.write(f"{account['Orders'][0]}")
                    st.write(f"{account['Orders'].index(order)}")
                    st.write(f"{order}")
                    for i in range(len(account['Orders'])):
                        #try:
                            if order == order:
                                account['Orders'].pop(account['Orders'].index(order))
                                account['Fufilled Orders'].pop(i)
                                
                    for f in range(len(RLU)):
                        if RLU[f]['User'] == account['User']:
                            RLU[f]["Fufilled Orders"] = account['Fufilled Orders']

                            file34 = open("Users.dat", "wb")
                            for c in range(len(RLU)):
                                pickle.dump(RLU[c], file34)
                    file34.close()


                        #except:
                            #pass

                for u in range(len(RLU)):
                    if RLU[u]['User'] == account['User']:
                        RLU[u]["Orders"] = account['Orders']

                        file44 = open("Users.dat", "wb")
                        for c in range(len(RLU)):
                            pickle.dump(RLU[c], file44)

                file44.close()




        else:
            st.write("No current orders.")
            # st.rerun()

    if selection == "Manage Products" and role == "Business Owner":
        st.title("Manage Your Products")
        st.divider()

        st.subheader("Add a New Product")

        product_name = st.text_input("Product Name")
        product_description = st.text_area("Product Description")
        product_price = st.number_input(
            "Product Price ($)",
            min_value=0.01,
        )

        if st.button("Add Product"):

            if not product_name.strip():
                st.error("Please enter a product name.")

            else:
                new_product = {
                    "Name": product_name.strip(),
                    "Description": product_description.strip(),
                    "Price": product_price,
                    "Home_Business": account["Business"]
                }

                account["Products"].append(new_product)

                for business in RLBO:
                    if business["User"] == account["User"]:
                        business["Products"] = account["Products"]
                        break

                Save_Business_Owners()

                st.success(f"{product_name} added successfully!")
                st.rerun()

        st.divider()

        st.subheader("Current Products")
        if not account["Products"]:
            st.info("You haven't added any products yet")

        else:
            for i, product in enumerate(account["Products"]):
                with st.expander(product["Name"]):
                    st.write("Edit Products")

                    with st.form(f"edit_product_{i}"):
                        edited_name = st.text_input(
                            "Product Name",
                            value=product["Name"],
                            key=f"name_{i}"
                        )

                        edited_description = st.text_area(
                            "Description",
                            value=product["Description"],
                            key=f"description_{i}"
                        )

                        edited_price = st.number_input(
                            "Price ($)",
                            min_value=0.01,
                            value=float(product["Price"]),
                            key=f"price_{i}"
                        )

                        update_product = st.form_submit_button(
                            "Save Changes"
                        )

                        if update_product:

                            if not edited_name.strip():
                                st.error("Name cannot be empty")

                            else:
                                account["Products"][i] = {
                                    "Name": edited_name.strip(),
                                    "Description": edited_description.strip(),
                                    "Price": edited_price,
                                    "Home_Business": account["Business"]
                                }

                                Save_Business_Owners()
                                st.success("Product Updated")
                                st.rerun()

                    if st.button("Remove Product", key=f"remove_{i}"):
                        account["Products"].pop(i)
                        Save_Business_Owners()
                        st.success("Product Removed")
                        st.rerun()

    if selection == "View Incoming Orders" and role == "Business Owner":
        st.title(f"Orders to fufill: {len(account['Order Fufill'])}")
        st.write("This is where you can view incoming orders.")
        st.divider()

        if len(account["Order Fufill"]) > 0:
            for order in account["Order Fufill"]:
                Total = 0
                st.subheader(f"Order for:  {order[0][0]}")
                if (len(order) > 1):
                    for i in range(len(order)):
                        st.write(f"Product:  {order[i][1]}")
                        st.write(f"Price:  ${order[i][2]}")
                        st.write()
                        Total += order[i][2]
                    st.write(f"**Total: ${round(Total, 2)}**")
                    if st.button("Cancel Order", key=f"{order}"):
                        # st.write("Confirm Deletion?")

                        for i in range(len(account['Order Fufill'])):
                            try:
                                if order == order:
                                    account['Order Fufill'].pop(account['Order Fufill'].index(order))
                                # st.write(f"{order == order}")

                            except:
                                pass

                        for j in range(len(RLBO)):
                            if RLBO[j]['User'] == account['User']:
                                RLBO[j]["Order Fufill"] = account['Order Fufill']

                                file55 = open("BusinessOwners.dat", "wb")
                                for c in range(len(RLBO)):
                                    pickle.dump(RLBO[c], file55)

                        file55.close()
                    for p in range(len(account["Order Fufill"])):
                        if st.button("Fufilled Order", key=f"{p}"):
                            for g in range(len(RLU)):
                                RLU[g]['Fufilled Orders'][p] = "True"
                                #st.write(f"{RLU[g]['Fufilled Orders']}")

                                file99 = open("Users.dat", "wb")
                                for c in range(len(RLU)):
                                    pickle.dump(RLU[c], file99)

                                file99.close()

                else:
                    st.write(f"Product:  {order[0][1]}")
                    st.write(f"Price:  ${order[0][2]}")
                    st.write()
                    Total = order[0][2]
                    st.write(f"**Total: ${Total}**")
                st.divider()


        else:
            st.write("No current orders.")

    if selection == "Manage Products" and role == "Admin":
        st.title("Manage All Products")
        st.caption("View and manage products from every registered business.")
        st.divider()

        if not RLBO:
            st.info("There are currently no registered businesses.")

        for i, business in enumerate(RLBO):

            st.subheader(business["Business"])

            if not business["Products"]:
                st.info("This business has no products.")
                continue

            for j, product in enumerate(business["Products"]):
                with st.expander(product["Name"]):
                    st.write(f"Business: {business['Business']}")

                    with st.form(f"admin_edit_{i}_{j}"):
                        new_name = st.text_input(
                            "Product Name",
                            value=product["Name"],
                            key=f"admin_name_{i}_{j}"
                        )

                        new_description = st.text_area(
                            "Description",
                            value=product.get("Description", ""),
                            key=f"admin_description_{i}_{j}"
                        )

                        new_price = st.number_input(
                            "Price ($)",
                            min_value=0.01,
                            value=float(product["Price"]),
                            key=f"admin_price_{i}_{j}"
                        )

                        if st.form_submit_button("Save Changes"):

                            if not new_name.strip():
                                st.error("Product name cannot be empty.")

                            else:
                                business["Products"][j] = {
                                    "Name": new_name.strip(),
                                    "Description": new_description.strip(),
                                    "Price": new_price
                                }

                                Save_Business_Owners()

                                st.success("Product updated!")
                                st.rerun()
                    confirm_delete = st.checkbox(
                        "Confirm product deletion",
                        key=f"confirm_product_{i}_{j}"
                    )

                    if st.button(
                            "Delete Product",
                            key=f"admin_delete_{i}_{j}",
                            disabled=not confirm_delete
                    ):
                        business["Products"].pop(j)

                        Save_Business_Owners()

                        st.success("Product deleted!")
                        st.rerun()

    if selection == "Customer Management" and role == "Admin":
        st.title("Customer Management")
        st.caption("View all registered customers.")
        st.divider()

        st.metric("Total Registered Customers", len(RLU))

        if not RLU:
            st.info("No customers have registered yet.")

        for i, customer in enumerate(RLU):
            with st.expander(customer["Name"]):
                st.write(f"**Name:** {customer['Name']}")
                st.write(f"**Username:** {customer['User']}")

                st.write(
                    f"**Total Orders:** {len(customer.get('Orders', []))}"
                )

                st.write(
                    f"**Cart Items:** {len(customer.get('Cart', []))}"
                )

                st.warning(
                    "This will delete this customer's account."
                )

                confirm = st.checkbox(
                    "Confirm customer deletion",
                    key=f"confirm_customer_{i}"
                )

                if st.button(
                        "Remove Customer",
                        key=f"remove_customer_{i}",
                        disabled=not confirm
                ):
                    RLU.pop(i)

                    Save_Users()

                    st.success("Customer successfully removed!")

                    st.rerun()

    if selection == "Business Management" and role == "Admin":
        st.title("Business Management")
        st.caption("View and manage registered businesses.")
        st.divider()

        st.metric("Registered Businesses", len(RLBO))

        if not RLBO:
            st.info("There are currently no registered businesses.")

        for i, business in enumerate(RLBO):

            with st.expander(business["Business"]):

                st.write(f"**Business Name:** {business['Business']}")
                st.write(f"**Owner:** {business['Name']}")
                st.write(f"**Username:** {business['User']}")

                st.write(
                    f"**Products:** {len(business.get('Products', []))}"
                )

                st.write(
                    f"**Orders:** {len(business.get('Orders', []))}"
                )

                st.warning(
                    "Removing this business will also remove its owner account."
                )

                confirm = st.checkbox(
                    "Check this to remove account",
                    key=f"confirm_business_{i}"
                )

                if st.button(
                        "Remove Business",
                        key=f"remove_business_{i}",
                        disabled=not confirm
                ):
                    RLBO.pop(i)

                    Save_Business_Owners()

                    st.success("Business successfully removed!")
                    st.rerun()

    if selection == "User Statistics" and role == "Customer":

        st.title("My Statistics")
        st.caption("View your shopping activity on Local-E.")
        st.divider()

        stats = Customer_Statistics(account)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Money Spent",
                f"${stats['Money Spent']:.2f}"
            )

        with col2:
            st.metric(
                "Orders Sent",
                stats["Orders Sent"]
            )

        col3, col4 = st.columns(2)

        with col3:
            st.metric(
                "Businesses Purchased From",
                stats["Businesses Purchased From"]
            )

        with col4:
            st.metric(
                "Products Purchased",
                stats["Products Purchased"]
            )

    if selection == "Business Statistics" and role == "Business Owner":

        st.title("Business Statistics")
        st.caption("View your business's performance.")
        st.divider()

        stats = Business_Statistics(account)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Orders",
                stats["Total Orders"]
            )

        with col2:
            st.metric(
                "Unique Customers",
                stats["Unique Customers"]
            )

        with col3:
            st.metric(
                "Money Received",
                f"${stats['Money Received']:.2f}"
            )

    if selection == "App Statistics" and role == "Admin":


        
        st.title("Application Statistics")
        st.caption("Overall Local-E application performance.")
        st.divider()

        stats = Admin_Statistics()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Customers",
                stats["Total Customers"]
            )

        with col2:
            st.metric(
                "Businesses",
                stats["Total Businesses"]
            )

        with col3:
            st.metric(
                "Administrators",
                stats["Total Admins"]
            )

        st.divider()

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric(
                "Products Listed",
                stats["Total Products"]
            )

        with col5:
            st.metric(
                "Total Orders",
                stats["Total Orders"]
            )

        with col6:
            st.metric(
                "Platform Revenue",
                f"${stats['Total Revenue']:.2f}"
            )

        st.divider()

        st.subheader("Customer Activity")

        st.metric(
            "Unique Customers Who Have Ordered",
            stats["Unique Customers"]
        )
    
    if selection == "Profile":
        for i in range(len(RLU)):
            if RLU[i]['User'] == account['User']:
                st.title(f"{account['User']}")
                st.divider()
                st.write(f"Name: {account['Name']}")
                NN = st.text_input("New Name")
                RLU[i]['Name'] = NN
                st.write(f"Password: {account['Password']}")
                NP = st.text_input("New Password")
                RLU[i]['Password'] = NP
                if st.button("Submit"):
                    Save_Users()
                    account['Name'] = NN
                    account['Password'] = NP
                    st.rerun()
                    
    if selection == "Profile" and role == "Business Owner":
        for i in range(len(RLBO)):
            if RLBO[i]['User'] == account['User']:
                st.title(f"{account['User']}")
                st.divider()
                st.write(f"Name: {account['Name']}")
                NN = st.text_input("New Name")
                RLBO[i]['Name'] = NN
                st.write(f"Password: {account['Password']}")
                NP = st.text_input("New Password")
                RLBO[i]['Password'] = NP
                if st.button("Submit"):
                    Save_Users()
                    account['Name'] = NN
                    account['Password'] = NP
                    st.rerun()
    
        



st.markdown("""
<style>
  [data-testid="stSidebar"] img {
    width: 150px;
    height: 150px;
    object-fit: contain;
    display: block;
    margin: 10px auto 25px auto;
}

    .stApp {
        background-color: skyblue;
    }

    .login-title {
        font-family: Georgia;
        font-size: 64px;
        text-align: center;
        color: black;
    }

    .stTextInput label {
        font-family: Georgia;
        font-size: 24px;
    }

    .stTextInput input {
        font-family: Georgia;
        font-size: 24px;
    }

    .stButton button {
        font-family: Georgia;
        font-size: 32px;
    }


</style>
""", unsafe_allow_html=True)

st.sidebar.image("Local-E.png", width=150)

if st.session_state.screen == "welcome":
    st.title("Welcome to Local-E!")
    st.write("Please Log In or Sign Up")

    st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        display: none;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            st.session_state.screen = "login"
            st.rerun()

    with col2:
        if st.button("Sign Up"):
            st.session_state.screen = "signup"
            st.rerun()


elif st.session_state.screen == "login":

    st.markdown(
        '<div class="login-title">Login</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
        <style>
        [data-testid="stSidebar"] {
            display: none;
        }
        </style>
        """, unsafe_allow_html=True)

    username = st.text_input(
        "Username",
        key="login_username"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Login", key="login_button"):

        if not username or not password:

            st.error("Please enter a username and password.")

        elif LoginScr(username, password):

            st.session_state.screen = "dashboard"
            st.rerun()

        else:

            st.error("Incorrect username or password.")

    if st.button("Back"):
        st.session_state.screen = "welcome"
        st.rerun()

    if st.button("Create an Account"):
        st.session_state.screen = "signup"
        st.rerun()

elif st.session_state.screen == "signup":

    st.markdown(
        '<div class="login-title">Sign Up</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
           <style>
           [data-testid="stSidebar"] {
               display: none;
           }
           </style>
           """, unsafe_allow_html=True)

    account_type = st.radio(
        "Account Type",
        ["Customer", "Business Owner"],
        key="account_type"
    )

    with st.form("signup_form"):

        new_name = st.text_input(
            "Full Name",
            key="signup_name"
        )

        new_username = st.text_input(
            "Username",
            key="signup_username"
        )

        new_password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        business_name = ""

        if account_type == "Business Owner":
            business_name = st.text_input(
                "Business Name",
                key="business_name"
            )

        signup_button = st.form_submit_button("Sign Up")

        if signup_button:

            if not new_name.strip() or not new_username.strip() or not new_password or not confirm_password:
                st.error("Please fill out all of the fields.")

            elif new_password != confirm_password:
                st.error("Passwords do not match.")

            elif account_type == "Business Owner" and not business_name.strip():
                st.error("Please enter your business name.")

            elif account_type == "Customer":

                SignUp(
                    new_username,
                    new_password,
                    new_name
                )

            elif account_type == "Business Owner":

                BusinessSignUp(
                    new_username,
                    new_password,
                    new_name,
                    business_name
                )

    if st.button("Back"):
        st.session_state.screen = "welcome"
        st.rerun()


elif st.session_state.screen == "dashboard":

    if st.session_state.logged_in:
        Dashboard()

        if st.button("Back"):
            st.session_state.screen = "welcome"
            st.rerun()

    else:
        st.session_state.screen = "welcome"
        st.rerun()


