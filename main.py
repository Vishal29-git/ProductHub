from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product  #structure of the input
from database import session, engine
import database_models
from sqlalchemy.orm import Session


app= FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)

products=[
    Product(id=1,name="phone",description="buying phone",price=99,quantity=10),
    Product(id=2,name="laptop",description="buying laptop",price=999,quantity=140),
    Product(id=3,name="watch",description="buying watch",price=94,quantity=40),
    Product(id=4,name="car",description="buying car",price=1999,quantity=150)    
]

def init_db():
    db=session()
    
    count=db.query(database_models.Product).count
    
    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump())) #model_dump-convert pydantic to dic,**unpacking-take a value from collcetion &pass them one by one auto 
        db.commit()
    
init_db()    


#dependency injuction (Getting what you need instead of creating it yourself)
def get_db():
    db=session()#new db session. used for take to db
    try:
        yield db#temp return the db value,after return the function will pause,when the requsting is finish the func continous from the next line.
    finally:    
        db.close()

#GET method- Read
@app.get("/products")
def get_all_products(db: Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int,db: Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:  
        return db_product
    return "products not found"


#POST method- Create
@app.post("/products")
def add_product(product:Product,db: Session=Depends(get_db)): #(product(new):product(type)) which means new product is follow sturucture of the previews project
    db.add(database_models.Product(**product.model_dump()))
    db.commit() 
    return product

#PUT method- Update
@app.put("/products/{id}")
def update_product(id:int, product:Product,db: Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name= product.name
        db_product.description= product.description
        db_product.price= product.price
        db_product.quantity= product.quantity
        db.commit()
        return "product updated"
    else:
        return "not product found"        


#DELETE Method- Delete
@app.delete("/products/{id}")
def delete_product(id:int,db: Session=Depends(get_db)): #id is enough to delete the product
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return "product not deleted"   

                   
    

    