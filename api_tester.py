import requests
import logging

logging.root.handlers = [] 

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)
def fetch_github_user(username):
    url=f"https://api.github.com/users/{username}"
    logger.info(f"getting users info {username}")
    try:
        response=requests.get(url,timeout=10)
        if response.status_code==200:
            logger.info(f"Success — got data for {username}")
            data=response.json()
            return data
        elif response.status_code==404:
            logger.warning(f"User {username} not found")
        else:
            logger.error(f"Unexpected status code: {response.status_code}")
            return None
    except requests.exceptions.Timeout:
        logger.error(f"Taking too late to respond")
        return None
    except requests.exceptions.ConnectionError:
        logger.error(f"Connection not found")
        return None
    
# --- test 1: real user ---
user = fetch_github_user("torvalds")
if user:
    print(f"Name        : {user['name']}")
    print(f"Username    : {user['login']}")
    print(f"Public repos: {user['public_repos']}")
    print(f"Followers   : {user['followers']}")

print("---")

# --- test 2: fake user ---
fake = fetch_github_user("thisuserdoesnotexist99999")
if fake is None:
    print("User not found — returned None as expected")