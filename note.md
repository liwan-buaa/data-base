## 基本结构化查询语言
1. 单表CRUD:
 * 创建表

        CREATE TABLE Users(
            name VARCHAR(128),
            email VARCHAR(128)
        )

 * SQL INSERT:`INSERT INTO Users(name,email) VALUES('lwwww','liwan@buaa.edu.cn')`
 * SQL DElETE:`DELETE FROM Users WHERE email='liwan@buaa.edu.cn'`,删除所有`email='liwan@buaa.edu.cn'`的行
 * SQL UPDATE:`UPDATE Users SET name='lw' WHERE email='123456'`,`UPDATE Users`表明对Users表进行更新操作，`SET name='lw' WHERE email='123456'`表示具体操作内容：将`email`为 **123456** 的`name`设置为 **lw**
 * 检索记录（`select`）:`SELECT * FROM Users WHERE email='123456'`等价于`SELECT name,email FROM Users WHERE email='123456'`,`select`后的参数表示所选取的列，可继续添加关键字`ORDER BY`对所选内容排序`SELECT name,email FROM Users WHERE email='123456' ORDER BY name`

 2. 数据建模（basic rule:同一列不出现相同字符串）
 * 三种键
   * 主键（primary key）：主键是表中的一个或多个列，其值能唯一地标识表中的每一行记录，由数据库自动分配
   * 外键（foreign key）：它引用了另一个表的主键（from_id）
   * 逻辑键（logical key）：Table 中的一个字段（name）

            CREATE TABLE Artist(
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
            name TEXt
            )

            CREATE TABLE Genre(
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
            name TEXt
            )

            CREATE TABLE Album(
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
            artist_id INTEGER,
            title TEXT
            )

            CREATE TABLE Track(
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
            title TEXT,
            album_id INTEGER,
            genre_id INTEGER,
            len INTEGER,rating INTEGER,count INTEGER
            )

            INSERT INTO Artist(name) VALUES('lw')  # 主键自动生成不用插入
            INSERT INTO Artist(name) VALUES('ysy')

            INSERT INTO Genre(name) VALUES('rock');
            INSERT INTO Genre(name) VALUES('metal')

            INSERT INTO Album(title,artist_id) VALUES('Who Made Who',2);
I           NSERT INTO Album(title,artist_id) VALUES('IV',1)  # artist_id是外键

            insert into Track (title, rating, len, count, album_id, genre_id) values ('Black Dog', 5, 297, 0, 2, 1);
            insert into Track (title, rating, len, count, album_id, genre_id) values ('Stairway', 5, 482, 0, 2, 1);
            insert into Track (title, rating, len, count, album_id, genre_id) values ('About to Rock', 5, 313, 0, 1, 2);
            insert into Track (title, rating, len, count, album_id, genre_id) values ('Who Made Who', 5, 207, 0, 1, 2);

3. 使用**JOIN——ON**重构数据：链接各个Table

        SELECT Album.title,Artist.name FROM Album,Artist ON Album.artist_id=Artist.id
        SELECT Track.title,Genre.name FROM Track,Genre ON Track.genre_id=Genre.id


4. SQL中的多对多关系：建立一个联接表

        CREATE TABLE User(
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
        name TEXT,
        email TEXT
        );
        CREATE TABLE Course(
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
        title TEXT
        );
        CREATE TABLE Member(
        user_id INTEGER,
        course_id INTEGER,
        role INTEGER,
        PRIMARY KEY (user_id,course_id)  # 以(user_id,course_id)键对作为主键，唯一
        )；

        INSERT INTO User (name, email) VALUES ('Jane', 'jane@tsugi.org');
        INSERT INTO User (name, email) VALUES ('Ed', 'ed@tsugi.org');
        INSERT INTO User (name, email) VALUES ('Sue', 'sue@tsugi.org');

        INSERT INTO Course (title) VALUES ('Python');
        INSERT INTO Course (title) VALUES ('SQL');
        INSERT INTO Course (title) VALUES ('PHP');

        INSERT INTO Member (user_id, course_id, role) VALUES (1, 1, 1);
        INSERT INTO Member (user_id, course_id, role) VALUES (2, 1, 0);
        INSERT INTO Member (user_id, course_id, role) VALUES (3, 1, 0);
        INSERT INTO Member (user_id, course_id, role) VALUES (1, 2, 0);
        INSERT INTO Member (user_id, course_id, role) VALUES (2, 2, 1);
        INSERT INTO Member (user_id, course_id, role) VALUES (2, 3, 1);
        INSERT INTO Member (user_id, course_id, role) VALUES (3, 3, 0);

        SELECT User.name, Member.role, Course.title
        FROM User JOIN Member JOIN Course
        ON Member.user_id = User.id AND Member.course_id = Course.id
        ORDER BY Course.title, Member.role DESC, User.name