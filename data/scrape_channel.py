import pandas as pd
import numpy as np
import pickle
import requests
import random
import os

# Get API keys from environment variable
API_KEYS = os.getenv('YOUTUBE_API_KEYS', '').split(',')
if not API_KEYS or API_KEYS == ['']:
    raise ValueError("Please set YOUTUBE_API_KEYS environment variable with comma-separated API keys")

channel_data = {
    "channelTitle": [], "ChannelDescription": [], "ChannelPublishedAt": [],
    "channel_videoCount": [], "channel_commentCount": [], "channel_subscriberCount": [],
    "channel_ViewCount": []
}
channel_dict = {}

# Extract the unique channel id list from saved "video_datafile" pickled file.
filename = "video_datafile"
with open(filename, 'rb') as fileObject:
    video_dict = pickle.load(fileObject)

channel_ids = set(video_dict["channelId"])
print(len(channel_ids))

file_name = "channelIdList"
print(f"------ Saved at----{file_name}")
with open(file_name, 'wb') as fileObject:
    pickle.dump(channel_dict, fileObject)


def add_data(i, key1, key2, key3, ch_id="", channel=False):
    """Add data to channel dictionary or channel_data list"""
    if not channel:
        try:
            channel_dict[ch_id][key1] = i[key2][key3]
        except Exception as err:
            print(err)
            channel_dict[ch_id][key1] = None
    else:
        try:
            channel_data[key1].append(channel_dict[key2][key3])
            print(len(channel_data["channelTitle"]))
        except Exception as err:
            print(err)


def get_url_list(new_lst_len, lst):
    """Generate list of API URLs for batch requests"""
    url_list = []
    r = (new_lst_len - (new_lst_len) % 50) + 1

    for j in range(0, r, 50):
        if j == r - 1:
            v_id = ",".join(lst[j:])
        else:
            v_id = ",".join(lst[j+0:j+50])

        k = random.randint(0, len(API_KEYS) - 1)
        API_KEY = API_KEYS[k]
        url = f"https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&id={v_id}&key={API_KEY}"
        url_list.append(url)
    
    return url_list


if __name__ == "__main__":
    # Since there are videos in the dataset which are not of the same channel,
    # therefore unique channel ids are extracted and further requested to collect data.
    filename = "channelIdList"
    with open(filename, 'rb') as fileObject:
        lst = pickle.load(fileObject)
    
    lst = set(lst)
    lst = list(lst)
    new_lst_len = len(lst)
    print("Set(channels list)", new_lst_len)

    url_list = get_url_list(new_lst_len, lst)
    print("url list length", len(url_list))

    c = 0
    for urls in url_list:
        print(c)
        r = requests.get(urls)
        get_json = r.json()

        for i in get_json["items"]:
            channel_dict[i["id"]] = {}
            add_data(i, key1="channelTitle", key2="snippet", key3="title", ch_id=i["id"])
            add_data(i, key1="ChannelDescription", key2="snippet", key3="description", ch_id=i["id"])
            add_data(i, key1="ChannelPublishedAt", key2="snippet", key3="publishedAt", ch_id=i["id"])
            add_data(i, key1="channel_ViewCount", key2="statistics", key3="viewCount", ch_id=i["id"])
            add_data(i, key1="channel_commentCount", key2="statistics", key3="commentCount", ch_id=i["id"])
            add_data(i, key1="channel_subscriberCount", key2="statistics", key3="subscriberCount", ch_id=i["id"])
            add_data(i, key1="channel_videoCount", key2="statistics", key3="videoCount", ch_id=i["id"])

        print(len(channel_dict))
        c += 1

    file_name = "channels_dict"
    print(f"------ Saved at----{file_name}")
    with open(file_name, 'wb') as fileObject:
        pickle.dump(channel_dict, fileObject)

    # We use the saved data of unique channels and further form the final dataset of all channels.
    filename = "channelIdList"
    with open(filename, 'rb') as fileObject:
        lst = pickle.load(fileObject)

    print(len(lst))
    keys = channel_dict.keys()
    error = 0
    
    for i, channelId in enumerate(lst):
        if i % 10000 == 0:
            print(i)
        if channelId in keys:
            add_data(channelId, key1="channelTitle", key2=channelId, key3="channelTitle", channel=True)
            add_data(channelId, key1="ChannelDescription", key2=channelId, key3="ChannelDescription", channel=True)
            add_data(channelId, key1="ChannelPublishedAt", key2=channelId, key3="ChannelPublishedAt", channel=True)
            add_data(channelId, key1="channel_ViewCount", key2=channelId, key3="channel_ViewCount", channel=True)
            add_data(channelId, key1="channel_commentCount", key2=channelId, key3="channel_commentCount", channel=True)
            add_data(channelId, key1="channel_subscriberCount", key2=channelId, key3="channel_subscriberCount", channel=True)
            add_data(channelId, key1="channel_videoCount", key2=channelId, key3="channel_videoCount", channel=True)
        else:
            print(channelId)
            print("error", error)
            error += 1

    file_name = "channels_datafile"
    with open(file_name, 'wb') as fileObject:
        pickle.dump(channel_data, fileObject)
    
    print(f"------ Saved at---{file_name}")
