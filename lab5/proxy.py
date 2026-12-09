class FileServer:
    def download(self, name):
        return f"Содержимое файла {name}"

class DownloadCounterProxy:
    def __init__(self, server):
        self.server = server
        self.counter = 0

    def download(self, name):
        self.counter += 1
        return self.server.download(name)


proxy = DownloadCounterProxy(FileServer())
print(proxy.download("notes.txt"))
print(proxy.download("notes.txt"))
print("Скачали раз:", proxy.counter)
