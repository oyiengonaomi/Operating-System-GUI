import threading
import urllib.request
import tkinter as tk

MAX_CONCURRENT_DOWNLOADS = 3
semaphore = threading.Semaphore(MAX_CONCURRENT_DOWNLOADS)

def download(url, status_label):
    with semaphore:
        status_label.config(text=f"Downloading {url}...")

        response = urllib.request.urlopen(url)
        data = response.read()

        status_label.config(text=f"Finished downloading {url}")

        return data

def main():
    # Get values from Spinboxes
    num_urls = int(num_urls_spinbox.get())

    # URL to download (you can add more URLs as needed)
    urls = [
        'https://www.ietf.org/rfc/rfc791.txt',
        'https://www.ietf.org/rfc/rfc792.txt',
        'https://www.ietf.org/rfc/rfc793.txt',
        'https://www.ietf.org/rfc/rfc794.txt',
        'https://www.ietf.org/rfc/rfc795.txt',
    ]

    threads = []
    status_labels = []

    for i in range(min(num_urls, len(urls))):
        status_label = tk.Label(root, text=f"Waiting for {urls[i]}")
        status_label.pack(pady=2)
        status_labels.append(status_label)

    for i in range(min(num_urls, len(urls))):
        thread = threading.Thread(target=download, args=(urls[i], status_labels[i]))
        threads.append(thread)
        thread.start()

        # Limit the number of concurrent downloads
        if len(threads) >= MAX_CONCURRENT_DOWNLOADS:
            for t in threads:
                t.join()
            threads = []

    # Wait for any remaining threads to complete
    for thread in threads:
        thread.join()

    # Update the GUI with download information
    result_text.config(state=tk.NORMAL)
    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, "Download Information:\n")

    for url in urls[:num_urls]:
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

# Create a Text widget for displaying download information
result_text = tk.Text(root, wrap=tk.WORD, height=10, width=50)
result_text.pack(padx=10, pady=10)

# Create a button to run the downloads
download_button = tk.Button(root, text="Download", command=main)
download_button.pack(pady=10)

# Run the Tkinter main loop
root.mainloop()

