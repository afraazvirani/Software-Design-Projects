# 📚 C++ Academic Projects Collection

![C++](https://img.shields.io/badge/Language-C++-blue.svg)
![OOP](https://img.shields.io/badge/Concepts-OOP-green.svg)
![Console App](https://img.shields.io/badge/Type-Console%20Applications-orange.svg)
![Status](https://img.shields.io/badge/Project-Academic-blueviolet.svg)

This repository contains two C++ console-based academic projects demonstrating problem-solving, function design, and object-oriented programming principles.

---

# 🚦 Project 1: Toll Rate Calculator

## 📌 Overview

The Toll Rate Calculator determines toll charges based on:

- Current hour (integer input)
- Whether it is morning
- Whether the day is a weekend

The program calculates and outputs predetermined toll rates depending on the time and day entered by the user.

---

## 🎯 Goals

- Calculate toll rate dynamically
- Accept user input for date and time
- Apply conditional logic based on:
  - Weekday vs Weekend
  - Morning vs Non-morning
  - Hour of the day

---

## ⚙️ Functional Requirements

- Function `calc_toll(int hour, bool isMorning, bool isWeekend)`
- Compute toll rate using predefined rules
- Output correct toll charge based on inputs

---

## 🛠 Concepts Used

- Functions with parameters
- Conditional logic
- Boolean evaluation
- User input handling
- Structured program flow

---

# 🎓 Project 2: Dean’s List Management System

## 📌 Overview

The Dean’s List Management System identifies students who qualify for the Dean’s List based on GPA criteria.

Students with a GPA of **3.5 or higher** are added to the Dean’s List and displayed with their details.

---

## 🎯 Goals

- Create structured Student and Course classes
- Store student records
- Evaluate GPA eligibility
- Output qualified students

---

## ⚙️ Functional Requirements

- Create `Student` objects (First Name, Last Name, GPA)
- Create `Course` class to manage students
- Add students to course list
- Check GPA ≥ 3.5
- Output Dean’s List (Name + GPA)

---

## 🏗 OOP Concepts Used

- Classes and objects
- Encapsulation
- Member functions
- STL containers (e.g., vector)
- Conditional filtering logic

---

# 🚀 How to Run

### Compile
```bash
g++ filename.cpp -o program
