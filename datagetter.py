import requests, os
import pickle
from dotenv import load_dotenv

load_dotenv()

cookies: dict[str, str] = { "session": os.getenv("SESSION", "") }
assert(cookies["session"] != "") # probably a better way to do this but the linter doesn't complain at me when it has a default so

def get_day(day: int):
    data = pickle.load(open("data.pkl", "rb"))

    if not day in data:
        req = requests.get(f"https://adventofcode.com/2026/day/{day}/input", cookies=cookies)
        data[day] = req.text
        pickle.dump(data, open("data.pkl", "wb"))

    return data[day].rstrip("\n")