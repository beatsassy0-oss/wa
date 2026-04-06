import sqlite3
d=sqlite3.connect('waf.db')
v=d.cursor()
data=v.execute('''drop table banned_ips''')

for i in data:
    print(i)