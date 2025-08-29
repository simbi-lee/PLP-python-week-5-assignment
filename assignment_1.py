# Parent class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB

    def make_call(self, number):
        print(f"Calling {number} from {self.model}...")

    def send_message(self, number, message):
        print(f"Sending message to {number}: {message}")

# Child class demonstrating inheritance & encapsulation
class SmartPhonePro(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.__camera_megapixels = camera_megapixels  # private attribute

    def take_photo(self):
        print(f"Taking photo with {self.__camera_megapixels} MP camera!")

    # Getter for private attribute
    def get_camera_info(self):
        return f"Camera: {self.__camera_megapixels} MP"

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy A52", 128)
phone2 = SmartPhonePro("Apple", "iPhone 15 Pro", 256, 48)

phone1.make_call("08012345678")
phone2.take_photo()
print(phone2.get_camera_info())