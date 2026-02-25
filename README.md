# Smart Library System

Python project demonstrating:

- OOP
- Magic Methods
- Decorators
- Closures
- Python Package Structure
- Duck Typing

## MRO Analysis

If DigitalBook inherits from Book and Software:

DigitalBook → Book → Software → object

Python uses the C3 Linearization algorithm.

## Duck Typing

The function borrow_item works for any object that has a .title attribute.