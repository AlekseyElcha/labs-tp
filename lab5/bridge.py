class PrintOut:
    def put(self, text):
        print(text)


class ListOut:
    def __init__(self):
        self.items = []

    def put(self, text):
        self.items.append(text)


class CalmGreeting:
    def __init__(self, out):
        self.out = out

    def say(self, name):
        self.out.put(f"Привет, {name}.")


class LoudGreeting:
    def __init__(self, out):
        self.out = out

    def say(self, name):
        self.out.put(f"ПРИВЕТ, {name.upper()}!!!")


box = ListOut()
CalmGreeting(PrintOut()).say("Алексей")
LoudGreeting(box).say("Алексей")
print("В списке:", box.items)
