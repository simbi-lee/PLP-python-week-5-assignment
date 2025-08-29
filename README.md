# Assignment 1: Design Your Own Class 🏗️

## Project Overview
This project demonstrates the creation of a Python class representing a **Smartphone**. It explores Object-Oriented Programming (OOP) concepts including **constructors**, **methods**, **inheritance**, and **encapsulation**.

## Features
- **Smartphone Class**
  - Attributes: `brand`, `model`, `storage`
  - Methods:
    - `make_call(number)`: Simulates making a call
    - `send_message(number, message)`: Simulates sending a text message

- **SmartPhonePro Class** (inherits from `Smartphone`)
  - Additional Attribute: `camera_megapixels` (private)
  - Methods:
    - `take_photo()`: Prints a message using camera
    - `get_camera_info()`: Returns the camera details (getter for encapsulated attribute)

## Key OOP Concepts Demonstrated
1. **Constructor (`__init__`)**
   - Initializes objects with unique values
2. **Inheritance**
   - `SmartPhonePro` inherits from `Smartphone`, reusing existing attributes and methods
3. **Encapsulation**
   - Private attribute `__camera_megapixels` is protected from direct access
4. **Methods**
   - Define object behaviors like making calls, sending messages, and taking photos

# Activity 2: Polymorphism Challenge 🎭

## Project Overview
This project demonstrates **polymorphism** in Python using classes that share the same method name but implement it differently. The example uses **Vehicles** with a common action `move()`.

## Features
- **Car Class**
  - Method: `move()` → prints `"Driving 🚗"`
- **Plane Class**
  - Method: `move()` → prints `"Flying ✈️"`
- **Boat Class**
  - Method: `move()` → prints `"Sailing ⛴️"`

## Key OOP Concepts Demonstrated
1. **Polymorphism**
   - Each class defines its own version of the `move()` method.
   - The same method name behaves differently depending on the object.
2. **Dynamic Method Calls**
   - Objects of different classes are treated uniformly in a loop, demonstrating runtime polymorphism.

## Author
**Grace**