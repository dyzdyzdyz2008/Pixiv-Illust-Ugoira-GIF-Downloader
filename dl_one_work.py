import requests
from pathlib import Path
import json
from PIL import Image
from io import BytesIO

from HeadersHandler import *
from get_ugoira_mata import get_ugoira_meta

def get_img_list_of_one_work(id:int):
    response = requests.get(
        f'https://www.pixiv.net/ajax/illust/{id}/pages', 
        cookies=get_cookies(), 
        headers=get_headers()
    )

    urls = []

    for img in json.loads(response.text)["body"]:
        urls.append(img["urls"]["original"])

    return urls

def download(id:int,path):
    urls = get_img_list_of_one_work(id)

    if "ugoira" in urls[0]:
        #动插画 ugoira(gif)
        ugoira_meta = get_ugoira_meta(id)
        frames = []

        for frame_index in range(0,ugoira_meta["frames"]):
            frame_url = urls[0].split('/')
            affix = frame_url[-1].split(".")[-1]
            frame_url[-1] = f"{id}_ugoira{frame_index}."+affix
            frame_url = '/'.join(frame_url)

            response = requests.get(
                frame_url, 
                cookies=get_cookies(), 
                headers=get_headers()
            )

            response.raise_for_status()
            im = Image.open(BytesIO(response.content))
            frames.append(im)
            print(f"{id}-get frame ok({len(frames)}/{ugoira_meta['frames']})")

        frames[0].save(
            Path(path) / f"{id}_ugoira.gif",
            save_all=True,
            append_images=frames[1:],
            duration=ugoira_meta["delay"],
            loop=0,
            optimize=True
        )

        print(f"{id}-integrate ok ({len(frames)} frames)")


    else:
        #普通插画 normal illust
        for i in range(0,len(urls)):
            img_name = f"{id}_p{i}.png"
            file_path = Path(path) / img_name

            response = requests.get(
                urls[i], 
                cookies=get_cookies(), 
                headers=get_headers()
            )

            print(f"{id}-get img ok({i+1}/{len(urls)})")

            with open(file_path,"wb") as f:
                f.write(response.content)

    

if __name__ == "__main__":
    #test
    # print(get_img_list_of_one_work(147217242))
    download(147217242,"testDownload")
