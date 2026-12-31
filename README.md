












<h1 align="center">🚚 𝗗𝗘𝗟𝗜𝗩𝗘𝗥𝗬 𝗗𝗔𝗧𝗔 𝗠𝗢𝗗𝗘𝗟 – 𝗦𝗤𝗟 𝗟𝗢𝗚𝗜𝗦𝗧𝗜𝗖𝗦 𝗦𝗬𝗦𝗧𝗘𝗠</h1>

## <p align="center">Database Design • Relationships • Real-world Logistics Simulation</p>






[![SQL Data](https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/SQL.jpg)](https://dreamerol.github.io/MIHAELA-KOSEVA-AI/)




<br>







<div align="center">

<a href="https://github.com/Dreamerol/CARDFOLIO">

<img
src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/mihaela%20koseva-PYTHON-22.jpg"
width="100%"
alt="Mihaela Koseva (Михаела Косева) • Sofia University (Софийски университет) • SMG (СМГ) • Sofia • GitHub: Dreamerol • github.com/Dreamerol • LinkedIn: Mihaela Koseva • Software Engineering • AI Engineer • Applied Machine Learning • Data Science • Python • C++ • Java • SQL • Mihaela Koseva (Михаела Косева)"
/>

</a>

</div>














<div align="center">



<table>
<tr>

<td align="center" width="12%">
<span style="font-size:1.55em;">🌐</span><br>
<span style="font-size:1.4em;"><a href="https://dreamerol.github.io/MIHAELA-KOSEVA-AI/">𝗪𝗘𝗕𝗦𝗜𝗧𝗘</a></span>
</td>


<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">⚛️</span><br>
<span style="font-size:1.4em;"><a href="https://github.com/Dreamerol/AI-STUDIO">𝗔𝗜𝗦𝗧𝗨𝗗𝗜𝗢</a></span>
</td>


<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">🟢</span><br>
<span style="font-size:1.4em;"><a href="https://github.com/Dreamerol/PORTFOLIO">𝗣𝗢𝗥𝗧𝗙𝗢𝗟𝗜𝗢</a></span>
</td>

<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">🧩</span><br>
<span style="font-size:1.4em;"><a href="https://github.com/Dreamerol/CARDFOLIO">𝗥𝗘𝗣𝗢𝗦</a></span>
</td>

<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">📊</span><br>
<span style="font-size:1.4em;"><a href="https://github.com/Dreamerol/ALLSTATS">𝗦𝗧𝗔𝗧𝗦</a></span>
</td>

<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">✅</span><br>
<span style="font-size:1.4em;"><a href="https://github.com/Dreamerol/RESUME">𝗥𝗘𝗦𝗨𝗠𝗘</a></span>
</td>

<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">🔗</span><br>
<span style="font-size:1.4em;"><a href="https://www.linkedin.com/in/mihaela-koseva-software-engineer">𝗟𝗜𝗡𝗞𝗘𝗗𝗜𝗡</a></span>
</td>

<td align="center"><span style="font-size:1.3em;">│</span></td>

<td align="center" width="12%">
<span style="font-size:1.55em;">✉️</span><br>
<span style="font-size:1.4em;"><a href="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/MIHAELA_KOSEVA_VIZITKA.jpg">𝗖𝗢𝗡𝗧𝗔𝗖𝗧</a></span>
</td>

</tr>
</table>

</div>














---





<div align="left">


<div align="left">








<br>





[![Check that the queries work](https://github.com/Dreamerol/DELIVERY-DATA-SQL-SYSTEM/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Dreamerol/DELIVERY-DATA-SQL-SYSTEM/actions/workflows/check.yml)

## ✨ Overview

A structured **SQL project** that models a basic **delivery system database**, including **clients, orders, menus, couriers, addresses**, and their relationships. This repository contains the **database schema**, **sample inserts**, and **example queries** to explore delivery data. The project demonstrates how to design and work with **relational databases using SQL**.  

It includes:

✔️ Well-structured tables for **clients, orders, couriers**, and related entities  
✔️ **Primary and foreign key relationships** to enforce data integrity  
✔️ **Sample data** for testing  
✔️ **SQL queries** for retrieving delivery tracking information 


<br>


<h2 align="center"><i>🚀 Master <b>SQL joins, aggregations & filters</b>.</i></h2>



---

## 🧱 Database Schema

The database has eight related tables:

| Table | What it stores |
|-------|----------------|
| `clients` | People who order, with their account and courier |
| `orders` | Date, address, menu and profit of each order |
| `delivers` | Couriers, their order and their way of delivering |
| `menus` | Meals and drinks |
| `addresses` | City and neighbourhood |
| `bank_accounts` | Type of the account and the money in it |
| `restaurants` | Name, location and courier |
| `ways_of_delivering` | With or without a car |

### 🎯 Relationships

```mermaid
erDiagram
    addresses ||--o{ orders : "delivered to"
    menus ||--o{ orders : "contains"
    orders ||--o| delivers : "carried by"
    ways_of_delivering ||--o{ delivers : "used by"
    orders ||--o| clients : "made by"
    bank_accounts ||--o| clients : "pays for"
    delivers ||--o| clients : "serves"
    delivers ||--o{ restaurants : "works with"
```

The **foreign keys** do not allow, for example, an order for an address that does not exist.

---


## 💻 Tech Stack

<div align="left">

<p>🗄️ <strong>MySQL / MariaDB</strong> – relational database design, queries, joins</p>

<p>🧩 <strong>Relational Databases</strong> – schema design, related tables</p>

<p>🔗 <strong>Data Integrity</strong> – primary & foreign keys, constraints</p>

<p>📊 <strong>Queries</strong> – joins, filtering, aggregations</p>


</div>



---



## 🧠 How It Works

This repository includes:

### 📌 Schema Files  
Define the database structure using `CREATE TABLE`.

### 📥 Insert Scripts  
Insert sample data into the tables for testing queries.

### 🔍 Select Queries  
Examples of real SQL usage:

- Find who made an order, who delivers it and where  
- Count the orders and sum the profit for each city  
- Find menus that nobody has ordered  
- Calculate how much money a client has after paying  

For example, the number of orders and the profit for each city:

| CITY | number_of_orders | profit |
|------|------------------|--------|
| Sofia | 3 | 208.69 |
| Dimitrovgrad | 1 | 37.88 |
| Pleven | 1 | 33.49 |


These example SQL queries demonstrate how to retrieve meaningful insights from a relational database.




---

## 💡 Core SQL Concepts

This project showcases:

### 🪪 Relational Structure  
Use of **primary keys** to uniquely identify rows and **foreign keys** to relate tables.

### 🧾 Joins  
Retrieve data from multiple tables by linking fields (e.g., `INNER JOIN`, `LEFT JOIN`).

### 📊 Filtering & Sorting  
Using `WHERE`, `ORDER BY`, and conditions to shape output.

### ✨ Aggregation  
Counting, grouping, and summarizing data (e.g., number of orders per city).

These concepts reflect standard practices in database design and querying.




---

## 📂 Included Files

| File | Description |
|------|-------------|
| `dostavki_project1.png` | ER diagram / project visual |
| `dostavki1.txt` | Raw SQL for creating tables |
| `insert_project.txt` | Sample insert data |
| `select.txt` | Example SELECT and UPDATE queries |
| `tests/check_queries.py` | Runs all files on MySQL and compares the results |




---

## 🔌 Getting Started

The files are for **MySQL** or **MariaDB**. Run them in this order:

```bash
mysql -u root -p < dostavki1.txt
mysql -u root -p < insert_project.txt
mysql -u root -p --table < select.txt
```

In PowerShell use `Get-Content dostavki1.txt | mysql -u root -p`, or import the files in phpMyAdmin.

To start again from the beginning, delete the database first with `DROP DATABASE dostavki;`.

---





## 🏁 Learning Outcomes

By exploring this project, you’ll gain experience with:

- Creating and linking relational tables  
- Writing SQL queries for real use cases  
- Analyzing delivery data using joins and conditions  
- Understanding database relationships






</div>


</div>







---






<br><br>














<h2 align="center">⭐ Explore repos & star favorites</h2>
<div align="center">
<p style="font-size:7px; line-height:1.2; letter-spacing:0.1px;">
Mihaela Koseva (Михаела Косева) • Sofia University (Софийски Университет) • SMG (СМГ) • Sofia • AI Engineer • Software Engineer • Applied AI • Applied Machine Learning • LLMs (Large Language Models) • RAG (Retrieval-Augmented Generation) • NLP (Natural Language Processing) • Information Retrieval • Vector Embeddings • Semantic Search • Deep Learning • Neural Networks • Model Optimization • Computer Vision • Image Processing • OpenCV • Object Detection • Data Science • Python • C++ • Java • SQL • PyTorch • TensorFlow • Scikit-learn • Pandas • NumPy • ETL • Data Modeling • Data Systems & APIs • MLOps • Git • GitHub: Dreamerol • github.com/Dreamerol
</p>
<p style="font-size:7px; opacity:0.7;">
© 2026 Mihaela Koseva (Михаела Косева) • Sofia University (Софийски Университет) • Original design
</p>
<p style="font-size:7px; opacity:0.7;">
🔗 GitHub:
<a href="https://github.com/Dreamerol" aria-label="Mihaela Koseva (Михаела Косева) • Sofia University (Софийски Университет) • SMG (СМГ) • Sofia • AI Engineer • Applied AI • Applied Machine Learning • Software Engineer • LLMs (Large Language Models) • RAG (Retrieval-Augmented Generation) • NLP (Natural Language Processing) • Information Retrieval • Vector Embeddings • Semantic Search • Deep Learning • Neural Networks • Model Optimization • Computer Vision • Image Processing • OpenCV • Object Detection • Data Science • Python • C++ • Java • SQL • PyTorch • TensorFlow • Scikit-learn • Pandas • NumPy • ETL • Data Modeling • Data Systems & APIs • MLOps • Git • GitHub: Dreamerol • github.com/Dreamerol">Dreamerol • Mihaela Koseva (Михаела Косева) • AI Engineer • Data & Computer Vision</a>
</p>
</div>






















<br><br><br>











<div align="center">

<a href="https://dreamerol.github.io/APPLIED-AI-ENGINEER/">
  <img 
    src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/MIHAELA%20KOSEVA-DREAMEROL.png"
    width="100%"
    alt="Mihaela Koseva (Михаела Косева), Sofia University (Софийски университет), Software Engineering, AI Engineer, Applied Machine Learning, Data Science, Software Engineer, Backend Engineer, REST APIs, Python, C++, Java, SQL"
  />
</a>

</div>












<br><br><br>









<table align="center" cellspacing="0" cellpadding="2">
<tr>

<td>
<a href="https://www.linkedin.com/in/mihaela-koseva-software-engineer" target="_blank">
<img src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/Butoni%20LINKEDIN.png" height="130"
alt="Mihaela Koseva (Михаела Косева), Sofia University (Софийски университет), Software Engineering, AI Engineer, Applied Machine Learning, Data Science, Software Engineer, Backend Engineer, REST APIs, Python, C++, Java, SQL">
</a>
</td>


<td>
<a href="https://github.com/Dreamerol" target="_blank">
<img src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/Butoni%20GITHUB.png" height="130"
alt="Mihaela Koseva (Михаела Косева), Sofia University (Софийски университет), Software Engineering, AI Engineer, Applied Machine Learning, Data Science, Software Engineer, Backend Engineer, REST APIs, Python, C++, Java, SQL">
</a>
</td>


<td>
<a href="https://github.com/Dreamerol/CARDFOLIO" target="_blank">
<img src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/Butoni%20REPOSITORIES.png" height="130"
alt="Mihaela Koseva (Михаела Косева), Sofia University (Софийски университет), Software Engineering, AI Engineer, Applied Machine Learning, Data Science, Software Engineer, Backend Engineer, REST APIs, Python, C++, Java, SQL">
</a>
</td>


<td>
<a href="https://github.com/Dreamerol/ALLSTATS" target="_blank">
<img src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/Butoni%20STATS.png" height="130"
alt="Mihaela Koseva (Михаела Косева), Sofia University (Софийски университет), Software Engineering, AI Engineer, Applied Machine Learning, Data Science, Software Engineer, Backend Engineer, REST APIs, Python, C++, Java, SQL">
</a>
</td>


<td>
<a href="https://github.com/Dreamerol/RESUME" target="_blank">
<img src="https://raw.githubusercontent.com/Dreamerol/Dreamerol/main/Butoni%20RESUME.png" height="130"
alt="Mihaela Koseva (Михаела Косева), Sofia University (Софийски университет), Software Engineering, AI Engineer, Applied Machine Learning, Data Science, Software Engineer, Backend Engineer, REST APIs, Python, C++, Java, SQL">
</a>
</td>

</tr>
</table>





<br><br><br>













