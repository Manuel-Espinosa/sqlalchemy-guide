# SQLAlchemy Student-Course ORM Guide

This repository is part of two companion Medium articles to support your learning journey in SQLAlchemy:

- 📘 [Mastering SQLAlchemy: Advanced ORM Techniques for Efficient Data Modeling and Querying](https://medium.com)
- 📗 [Mastering SQLAlchemy ORM: A Beginner's Guide](https://medium.com)

It demonstrates advanced ORM techniques in SQLAlchemy through a focused example of students and courses, including:

- Full CRUD operations
- Many-to-Many relationships
- Loading strategies (`joinedload`, `selectinload`)
- N+1 query problem simulation

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m database.setup
```

## Run Examples

```bash
python -m crud.create_student
python -m queries.n_plus_one_problem
python -m queries.joinedload_solution
python -m queries.joins
python -m queries.aggregation
python -m queries.filtering_conditions
python -m queries.subqueries_cte
python -m queries.raw_query

python -m transactions.manual_transaction
python -m transactions.context_manager
```