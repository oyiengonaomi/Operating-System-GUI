import threading
import urllib.request
import tkinter as tk

MAX_CONCURRENT_DOWNLOADS = 3
semaphore = threading.Semaphore(MAX_CONCURRENT_DOWNLOADS)

num_urls_spinbox = None
max_downloads_spinbox = None

def download(url):
    with semaphore:
        print(f"Downloading {url}...")
        
        response = urllib.request.urlopen(url)
        data = response.read()
        
        print(f"Finished downloading {url}")

        return data

def main():

    global num_urls_spinbox, max_downloads_spinbox

    # Get values from Spinboxes
    num_urls = int(num_urls_spinbox.get())
    max_downloads = int(max_downloads_spinbox.get())

    # URL to download (you can add more URLs as needed)
    urls = [
        'https://www.ietf.org/rfc/rfc791.txt',
        'https://www.ietf.org/rfc/rfc792.txt',
        'https://www.ietf.org/rfc/rfc793.txt',
        'https://www.ietf.org/rfc/rfc794.txt',
        'https://www.ietf.org/rfc/rfc795.txt',
    ]

    threads = []                             
    for url in urls:
        thread = threading.Thread(target=download, args=(url,))
        threads.append(thread)
        thread.start()



    # Wait for all threads to complete
    for thread in threads:
        thread.join()   
    
    # Update the GUI with download information
    result_text.config(state=tk.NORMAL)
    result_text.insert(tk.END, "Download Information:\n")

    for url in urls:
        result_text.insert(tk.END, f"{url}: Downloaded\n")

    result_text.config(state=tk.DISABLED)

# Create the main Tkinter window
root = tk.Tk()
root.title("Concurrent Downloads")

# Create Spinbox for the number of downloading URLs
num_urls_label = tk.Label(root, text="Number of URLs to download:")
num_urls_label.pack(pady=5)
num_urls_spinbox = tk.Spinbox(root, from_=1, to=5, width=5)
num_urls_spinbox.pack(pady=5)

# Create Spinbox for the maximum concurrent downloads
max_downloads_label = tk.Label(root, text="Maximum Concurrent Downloads:")
max_downloads_label.pack(pady=5)
max_downloads_spinbox = tk.Spinbox(root, from_=1, to=10, width=5)
max_downloads_spinbox.pack(pady=5)

# Create a Text widget for displaying download information
result_text = tk.Text(root, wrap=tk.WORD, height=10, width=50)
result_text.pack(padx=10, pady=10)

# Create a button to run the downloads
download_button = tk.Button(root, text="Download", command=main)
download_button.pack(pady=10)

# Run the Tkinter main loop
root.mainloop()
