import flask, atexit, psycopg2, os, dataclasses

@dataclasses.dataclass
class Product:
    id: int
    name: str
    price: float

app = flask.Flask(__name__)

conn = psycopg2.connect(
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"), 
    host=os.getenv("DB_HOST"), 
    port=os.getenv("DB_PORT")
)

cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id serial PRIMARY KEY, 
        name varchar(100), 
        price float
    );
""")

cur.execute("SELECT COUNT(*) FROM products;")
if cur.fetchone()[0] == 0:
    cur.execute("""
        INSERT INTO products (name, price) VALUES
        ('Product A', 1),
        ('Product B', 2),
        ('Product C', 3);
    """)

conn.commit()
cur.close()

@app.route("/")
def hello_world():
    cur = conn.cursor()
    
    cur.execute("""
        SELECT * 
        FROM products;
    """)
    
    data = [Product(*row) for row in cur.fetchall()]
    cur.close()

    return flask.render_template("index.html", products=data)

def shutdown():
    conn.close()

atexit.register(shutdown)