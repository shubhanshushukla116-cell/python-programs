import logging

# Step 1: Configure the logging system
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Step 2: Function for user login
def user_login(username):
    logging.info(f"User '{username}' logged in")
    print(f"{username} logged in successfully")

# Step 3: Function for user logout
def user_logout(username):
    logging.info(f"User '{username}' logged out")
    print(f"{username} logged out successfully")

# Step 4: Function to simulate an error
def generate_error():
    try:
        x = 10 / 0
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print("An error occurred and has been logged")

# Step 5: Main execution
user_login("Shubhanshu")
generate_error()
user_logout("Shubhanshu")
