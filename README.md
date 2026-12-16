# Pixiv-Illust-Ugoira-GIF-Downloader
A simple Python script to download Pixiv illustrations and ugoira (animated illustrations, GIF).

While normal illustrations in Pixiv can be fetched easily via direct URLs, downloading ugoira (GIF illustrations) are rather trickier. Only badly compressed frames (usually as a zip file) and some timing metadata are sent to your browser, instead of a ready-made GIF. 
However, I have found out a way that could get uncompressed original frames by recombining urls. 

Thus, this script can download `ultra-high quality source frames` and `assemble them to a GIF using the original timing metadata`.

## Usage
To use my script, please: 
1. Fill `__headers.py` with your own cookies and headers. (recommend https://curlconverter.com/)
2. Call `download(id:int, path)` from `dl_one_work.py` to download all pages or GIFs in one artwork,
   it will recognize normal illust and gif ugoira automatically.

## Dependencies
```bash
pip install -r requirements.txt
