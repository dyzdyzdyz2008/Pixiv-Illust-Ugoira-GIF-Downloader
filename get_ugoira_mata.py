import requests
from HeadersHandler import *


def get_ugoira_meta(id:int):
    response = requests.get(
        f'https://www.pixiv.net/ajax/illust/{id}/ugoira_meta', 
        cookies=get_cookies(), 
        headers=get_headers()
    )

    data = json.loads(response.text)

    return {
        "frames" : len(data["body"]["frames"]),
        "delay" : data["body"]["frames"][0]["delay"]
    }
    
if __name__ == "__main__":
    #test
    print(get_ugoira_meta(128960640))