"""
Script to scrape social links from YouTube channel pages
Note: This requires additional dependencies and may need updates based on YouTube's current page structure
"""
import requests
import pickle
from lxml import html
import concurrent.futures
from tqdm import tqdm

# Load channel IDs
filename = "channelIdList"
with open(filename, 'rb') as fileObject:
    urls = pickle.load(fileObject)

requests_made = 0
total_requests = 0
social_links_data = {}

def extract_social_links(channel_id):
    """Extract social links from a YouTube channel's about page"""
    global requests_made, total_requests
    
    url = f"https://www.youtube.com/channel/{channel_id}/about"
    
    try:
        page = requests.get(url, timeout=10)
        tree = html.fromstring(page.content)
        
        # Note: XPath may need to be updated based on YouTube's current page structure
        social_links = tree.xpath("//div[@class='about-metadata branded-page-box-padding clearfix ']/ul/li/a/@href")
        
        requests_made += 1
        return channel_id, social_links
    except Exception as e:
        print(f"Error processing {channel_id}: {e}")
        return channel_id, []


if __name__ == "__main__":
    print(f"Processing {len(urls)} channels...")
    
    # Use ThreadPoolExecutor for concurrent requests
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        # Submit all tasks
        future_to_url = {executor.submit(extract_social_links, url): url for url in urls}
        
        # Process completed tasks with progress bar
        for future in tqdm(concurrent.futures.as_completed(future_to_url), total=len(urls)):
            channel_id = future_to_url[future]
            try:
                channel_id, links = future.result()
                social_links_data[channel_id] = links
                total_requests += 1
            except Exception as e:
                print(f"Error: {e}")
    
    # Save results
    output_file = "social_links_data"
    with open(output_file, 'wb') as f:
        pickle.dump(social_links_data, f)
    
    print(f"\nProcessed {total_requests} channels")
    print(f"Saved to {output_file}")
