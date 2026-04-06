import sqlite3
def logs_attack(ip,path,payload,attack_type,score):
    db = sqlite3.connect('waf.db')
    cur = db.cursor()
    cur.execute("""INSERT INTO logs(ip,path,payload,attack_type,score)VALUES(?,?,?,?,?)""",
                (ip, path, payload, attack_type, score))
    db.commit()
    db.close()
def alogs(ip,path,payload,score,method):
    if method=='POST' :
        db = sqlite3.connect('waf.db')
        cur = db.cursor()
        cur.execute("""INSERT INTO alogs(ip,path,payload,score)VALUES(?,?,?,?)""",
                    (ip, path, payload, score))
        db.commit()
        db.close()

def get_logs():
    conn = sqlite3.connect(r"C:\Users\123\PyCharmMiscProject\Waf Project\waf.db")
    cursor = conn.cursor()
    cursor.execute("SELECT ip, path, payload, score ,timestamp FROM alogs ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def banned_ip(ip,reason):
    db = sqlite3.connect('waf.db')
    cur = db.cursor()
    cur.execute("""INSERT OR IGNORE INTO banned_ips(ip,reason) VALUES(?,?)""", (ip,reason))
    db.commit()
    db.close()

def is_banned(ip):
    db = (sqlite3.connect('waf.db'))
    cur = db.cursor()
    data=cur.execute('SELECT * FROM banned_ips WHERE ip=?',(ip,)).fetchone()
    db.close()
    if data:
        return True
    else:
        return False

def update_fingerprint(fp,ip):
    db = sqlite3.connect('waf.db')
    cur = db.cursor()
    ex=cur.execute('SELECT count FROM fingerprints WHERE fingerprint=?',(fp,)).fetchone()

    if ex:
        cur.execute('UPDATE fingerprints SET count=count+1 WHERE fingerprint=?',(fp,))
    else :
        cur.execute('INSERT INTO fingerprints(ip,fingerprint) VALUES(?,?)',(ip,fp))
    db.commit()
    db.close()


def score_fingerprint(fp):
    db = sqlite3.connect('waf.db')
    cur = db.cursor()
    data=cur.execute('SELECT count FROM fingerprints WHERE fingerprint=?',(fp,)).fetchone()
    db.close()
    if not data:
        return 3
    elif data[0]<4:
        return 2
    else:
        return 0