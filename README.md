# Instructions
- Clone the repository
- Create a branch called `technical-challenge` were you will be adding all your work.
- Update readme with an `Execution Instructions` section explaining how to run/test you implementation.

# Execution Instructions

## How to Run the Implementation

### Prerequisites
- Python 3.6 or higher installed on your system

### Steps to Run

1. **Clone the repository:**
```bash
git clone <repository-url>
cd prueba
```

2. **Run the doubly linked list program:**
```bash
python3 menu_program.py
```

### How to Test

The program provides an interactive menu with the following operations:

1. **Insert head** - Insert a new element at the beginning of the list
2. **Insert tail** - Insert a new element at the end of the list  
3. **Remove an element** - Remove an element by its data value
4. **Remove all duplicate nodes** - Remove all duplicates keeping only the first occurrence
5. **Search for an element** - Search for an element and return its index
6. **Size of the list** - Display the current size and all elements in the list
7. **Exit** - Exit the program

### Example Test Session

```
=== Options ===
1. Option 1: Insert head
2. Option 2: Insert tail
3. Option 3: Remove an element
4. Option 4: Remove all duplicate nodes
5. Option 5: Search for an element
6. Option 6: Size of the list
7. Option 7: Salir del programa

# Test inserting elements
Select option 1: Insert head
Enter data: 30
Select option 1: Insert head  
Enter data: 20
Select option 1: Insert head
Enter data: 10

# Test size
Select option 6: Size of the list
Expected output: List with 3 elements (10 -> 20 -> 30)

# Test search
Select option 5: Search for an element
Enter data to search: 20
Expected output: Found at node 1

# Test remove duplicates
Select option 1: Insert head
Enter data: 20  # Creates duplicate
Select option 4: Remove all duplicate nodes
Expected output: Removes duplicate 20, keeping first occurrence
```

# Challenge
### Doubly Linked lists

A doubly linked list is a data structure consisting of nodes, where each node contains data, a reference to the next node in the sequence, and a reference to the previous node.

**Example:**
```
      head
       |
       v
+------+------+     +------+------+     +------+------+     +------+------+     +------+------+     +------+------+      +------+------+
| prev | data |     | prev | data |     | prev | data |     | prev | data |     | prev | data |     | prev | data |      | prev | data |
|  -   |  10  | <---|  10  |  20  | <---|  20  |  30  | <---|  30  |  10  | <---|  10  |  15  | <---|  15  |  20  | <--- |  20  |  20  | <- tail
| next |      |---> | next |      |---> | next |      |---> | next |      |---> | next |      |---> | next |      | ---> | next |      |
|  20  |      |     |  30  |      |     |  10  |      |     |  15  |      |     |  20  |      |     |  20  |      |      |  -   |      |
+------+------+     +------+------+     +------+------+     +------+------+     +------+------+     +------+------+      +------+------+
                                                                   ^                                       ^                    ^
                                                            DUPLICATE OF 10                                |- DUPLICATES OF 20 -|
```

Your task is to implement a doubly linked list from scratch, supporting the following operations:
- Insert head
- Insert tail
- Remove an element (By index or value, your choice)
- Remove all duplicate nodes ensuring a single occurrence of each value is kept
- Search for an element, returning it's index if found
- Size of the list

Your code must be implemented to be as performant as possible. Additionally, be sure to include an example that tests your implementation.

# Additional details
- You can resolve the challenge using the programming language of your preference.

- You have 1 hour to complete the challenge.

- After finishing, upload the changes in a Pull Request, assign it to yourself and ensure you request review from any of the invited collaborators to your repository.


**Good luck :)**
