# 🚇 Cairo Metro Journey Planner

A Python-based Cairo Metro project designed to organize metro stations, manage metro lines, and demonstrate the practical implementation of fundamental Data Structures and Algorithms.

The project focuses on efficient station management, searching, sorting, and metro network statistics.

---

## 📌 Project Overview

The Cairo Metro Journey Planner represents the Cairo Metro network using Python data structures and algorithms.

The system organizes stations across three metro lines, including Line 3 branches, and provides functionality for station management, searching, sorting, and statistical analysis.

## ✨ Key Features

- Organizing metro stations and their associated lines.
- Identifying interchange stations.
- Managing stations using a Hash Table.
- Searching for stations using a Binary Search Tree (BST).
- Sorting station names using Merge Sort.
- Generating metro line statistics using Pandas.
- Performing data validation and testing.

## 🧠 Data Structures & Algorithms

### 1. Hash Table

A Hash Table is implemented to store and retrieve metro stations.

**Main functionalities:**
- Hash function for calculating station indexes.
- Inserting and searching for stations.
- Handling station lookup operations.

### 2. Binary Search Tree (BST)

A Binary Search Tree is implemented to organize metro station names.

**Main functionalities:**
- Inserting station names.
- Searching for existing stations.
- Checking whether a station exists in the tree.

### 3. Merge Sort

Merge Sort is implemented to arrange metro station names alphabetically.

**Main functionalities:**
- Divide-and-conquer sorting.
- Merging sorted sublists.
- Validating the output against Python's built-in `sorted()` function.

## 📊 Metro Statistics

Metro statistics are generated using Pandas DataFrame.

The statistics include:

- Total number of unique stations.
- Number of stations in each metro line.
- Identification of interchange stations.
- Displaying station names and their associated lines.
- Interchange station analysis.

### Statistics Preview

![Metro Statistics](demo_images/metro_statistics.png)

### Interchange Stations

![Interchange Stations](demo_images/interchange_stations.png)

## 🧪 Data Validation & Testing

Assertions are used to validate the implemented data structures and algorithms.

**Hash Table Testing**
- Verify that Maadi exists.
- Verify that Cairo University exists.
- Verify that a fake station does not exist.

**BST Testing**
- Verify that Maadi and Helwan exist.
- Verify that a fake station does not exist.

**Merge Sort Testing**
- Compare the custom Merge Sort output with Python's built-in sorting result.

**Data Validation**
- Check for duplicate station names.
- Check for empty station names.
- Verify station-line consistency.
- Validate interchange station status.

### Testing Results

![Testing Results](demo_images/testing.png)

## 📁 Project Structure

```text
Cairo-Metro-Project/
│
├── main.py
├── station.py
├── metro_data.py
├── Hashtable.py
├── BST.py
├── Merge_sort.py
├── Metro_Statistics.py
│
├── demo_images/
│   ├── metro_statistics.png
│   ├── interchange_stations.png
│   └── testing.png
│
└── README.md
```

*Update the filenames above to match your actual project files.*

## 🛠️ Technologies Used

- Python
- Pandas
- Data Structures
- Algorithms
- Git & GitHub

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Cairo-Metro-Project
```

### 3. Install dependencies

```bash
pip install pandas
```

### 4. Run the project

Run the main Python file:

```bash
python main.py
```

Run the metro statistics and testing file separately if required.

## 👩‍💻 Project Contributors

Developed as part of a Data Structures and Algorithms project.

---

**Cairo Metro Journey Planner — Organizing the Metro Network with Python.**
