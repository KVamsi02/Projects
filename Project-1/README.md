# Student Management System

A RESTful Student Management application developed using **Java, Spring Boot, Spring Data JPA, and Hibernate**. This project demonstrates how to build backend REST APIs and perform database operations using Spring Boot.

## 🚀 Technologies Used

- Java
- Spring Boot
- Spring Boot Web
- Spring Data JPA
- Hibernate
- SQL Database
- Maven
- REST APIs
- IntelliJ IDEA

## 📌 Features

- Add a new student
- Retrieve all students
- Retrieve student details by ID
- Manage student records through REST APIs
- Database operations using Spring Data JPA
- Object-relational mapping using Hibernate

## 📂 Project Structure

```text
student-management-system/
│
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── .../
│   │   │       ├── controller/
│   │   │       ├── service/
│   │   │       ├── repository/
│   │   │       ├── entity/
│   │   │       └── StudentManagementSystemApplication.java
│   │   │
│   │   └── resources/
│   │       └── application.properties
│   │
│   └── test/
│
├── pom.xml
├── mvnw
├── mvnw.cmd
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

Make sure you have installed:

- JDK
- IntelliJ IDEA
- Maven
- A supported relational database

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Student-Management-System.git
```

### 2. Open the Project

Open the cloned project in IntelliJ IDEA.

### 3. Configure Database

Update your `application.properties` file with your database configuration.

```properties
spring.datasource.url=YOUR_DATABASE_URL
spring.datasource.username=YOUR_DATABASE_USERNAME
spring.datasource.password=YOUR_DATABASE_PASSWORD

spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
```

Use your local database credentials. Do not commit passwords or other secrets to GitHub.

### 4. Run the Application

Run the main Spring Boot application class:

`StudentManagementSystemApplication.java`

Alternatively, use Maven:

```bash
./mvnw spring-boot:run
```

On Windows:

```bash
mvnw.cmd spring-boot:run
```

## 🔗 API Operations

The application provides REST endpoints for managing student records.

| HTTP Method | Operation |
|---|---|
| POST | Add a student |
| GET | Retrieve all students |
| GET | Retrieve a student by ID |

Refer to the controller classes for the exact endpoint URLs and request formats.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Developing RESTful APIs using Spring Boot.
- Understanding layered architecture.
- Implementing Spring Data JPA repositories.
- Working with Hibernate ORM.
- Performing database operations.
- Understanding the interaction between Controller, Service, and Repository layers.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/YOUR_USERNAME)

---

⭐ If you find this project useful, feel free to star the repository!
