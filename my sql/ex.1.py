import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", password="3306")
print("connected to mysql database")

mycursor = mydb.cursor()
mycursor.execute("create database if not exists test")
print("created database")
print("hello python learners")