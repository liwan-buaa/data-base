import sqlite3

conn=sqlite3.connect('emaildb.sqlite3') # 建立一个与 SQLite 数据库文件的连接
cur=conn.cursor() # 创建一个游标对象，用于执行 SQL 语句
cur.execute('''
DROP TABLE IF EXISTS Counts''') # 删除已存在的 Counts 表
cur.execute('''
CREATE TABLE Counts (email TEXT, count INTEGER)''')

fname=input('Enter file name: ')
if len(fname)<1:
    fname='mbox-short.txt'
fh=open(fname)
for line in fh:
    if not line.startswith('From: '):
        continue
    pieces=line.split()
    email=pieces[1]
    cur.execute('SELECT count FROM Counts WHERE email=?',(email,)) # '?'表示占位符，(email,)是一个元组,内容为所有占位符的替换值
    row=cur.fetchone()
    if row is None:
        cur.execute('INSERT INTO Counts (email, count) VALUES (?,1)',(email,))
    else:
        cur.execute('UPDATE Counts SET count=count+1 WHERE email=?',(email,))
conn.commit() # 提交当前事务，将内存中的数据库修改永久保存到磁盘文件中
sqlstr='SELECT email, count FROM Counts ORDER BY count DESC LIMIT 10'
for row in cur.execute(sqlstr):
    print(str(row[0]),row[1])
cur.close()