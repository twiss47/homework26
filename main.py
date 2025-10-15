import psycopg

db_info = {
    "dbname": "persons",
    "user": "postgres",
    "password": "1234",
    "host": "localhost",
    "port": 5432
}



conn = psycopg.connect(**db_info)

cur = conn.cursor()



def commit(func):
    def wrapper(*args,**kwargs):
        result = func(*args,**kwargs)
        conn.commit()

        print('succesfully commited')
        return result

    return wrapper



@commit
def insert_people(name:str,age:int,city:str):
    cur.execute("INSERT INTO person (name,age,city) VALUES(%s,%s,%s)",(name,age,city))
    print(f'{name} added to base')


insert_people('twis',15,'tashkent')





def permission_required(func):
        def wrapper(*args,**kwargs):
            result = func(*args,**kwargs)
            if not kwargs.get('role'):
                raise Exception('you must be admin')
            return result
        return wrapper


@permission_required
def check_role(**kwargs):
    return (f"return flogin successfully")


result = check_role(username = 'john',role = True)
print(result)


     

@permission_required
def create_post(**kwargs):
    title = kwargs.get("title")
    return f'Post {title} successfully added.'



@permission_required
def delete_post(**kwargs):
    post_id = kwargs.get("post_id")
    return f'Post id={post_id} successfully deleted.'



try:
   
    result = create_post(username="john", role="admin", title="Python Decorators")
    print(result)

    result = delete_post(username="john", role="admin", post_id=1)
    print(result)

    
    result = create_post(username="bob", role="user", title="Unauthorized Post")
    print(result)

except Exception as e:
    print(e)