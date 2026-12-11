import sqlite3


def create_tables(conn):
    cur = conn.cursor()
    cur.execute("CREATE TABLE patients (id INTEGER PRIMARY KEY, name TEXT, city TEXT)")
    cur.execute(
        "CREATE TABLE appointments "
        "(id INTEGER PRIMARY KEY, patient_id INTEGER, treatment TEXT, day TEXT)"
    )
    conn.commit()


def add_patient(conn, name, city):
    cur = conn.cursor()
    cur.execute("INSERT INTO patients (name, city) VALUES (?, ?)", (name, city))
    conn.commit()
    return cur.lastrowid


def add_appointment(conn, patient_id, treatment, day):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO appointments (patient_id, treatment, day) VALUES (?, ?, ?)",
        (patient_id, treatment, day),
    )
    conn.commit()


def appointments_on(conn, day):
    cur = conn.cursor()
    cur.execute(
        """
        SELECT patients.name, appointments.treatment
        FROM appointments
        JOIN patients ON appointments.patient_id = patients.id
        WHERE appointments.day = ?
        """,
        (day,),
    )
    return cur.fetchall()


conn = sqlite3.connect(":memory:")
create_tables(conn)

ali = add_patient(conn, "Ali", "Hyderabad")
sara = add_patient(conn, "Sara", "Karachi")

add_appointment(conn, ali, "scaling", "Kal")
add_appointment(conn, ali, "filling", "Parson")
add_appointment(conn, sara, "checkup", "Kal")

print("Kal ke appointments:", appointments_on(conn, "Kal"))
print("Parson ke appointments:", appointments_on(conn, "Parson"))

conn.close()
