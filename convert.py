from bs4 import BeautifulSoup
import pandas as pd

# File paths for your HTML files
followers_file = "followers_1.html"
following_file = "following.html"

# Function to extract names from an HTML file
def extract_names(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")
    # Adjust the tag and class based on the file's structure
    # Example: Look for <a> tags or specific classes containing names
    names = [tag.text.strip() for tag in soup.find_all("a")]
    return names

# Extract followers and following
followers = extract_names(followers_file)
following = extract_names(following_file)

# Save the data to CSV files
pd.DataFrame({"Followers": followers}).to_csv("followers_list.csv", index=False)
pd.DataFrame({"Following": following}).to_csv("following_list.csv", index=False)

print("Data has been successfully extracted and saved as CSV files!")

following = pd.read_csv("following_list.csv")["Following"].tolist()
followers = pd.read_csv("followers_list.csv")["Followers"].tolist()

# Find people you're following who are not following you back
not_following_back = [user for user in following if user not in followers]

# Save the result to a new CSV file
pd.DataFrame({"Not Following Back": not_following_back}).to_csv("not_following_back.csv", index=False)

print("List of people not following you back has been saved to 'not_following_back.csv'.")