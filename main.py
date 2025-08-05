from fastapi import FastAPI, HTTPException, Header
import pandas as pd

app = FastAPI()
password = "12345"

# endpoint 1 -> membuka halaman utama
@app.get('/')
def getMain(): 
    return {
        "message" : "Welcome!"
    }
#endpoint 2 -> menampilkan data csv
@app.get("/detail")
def getDetail():
    df = pd.read_csv('data.csv')

    return{
        "message" : "This is detail page",
        "data" : df.to_dict(orient="records")
    }

#endpoint 3 -> menampilkan data specific sesuai filter
#path-parameter -> sebuah input yg bisa dimasukkan ke dalam URL
@app.get("/detail/{id}")
def getDataById(id: int):
    df = pd.read_csv('data.csv')

     #filter
    result = df.query(f"id =={id}")

    #cek apakah hasil filter ada isinya
    #ada -> success, gaada -> error
    if result.empty :
        #error
        raise HTTPException(status_code=404, detail="Data tidak ditemukan!")

    return{
        "data" :result.to_dict(orient="records")
    }

#endpoint 4 -> delete data by id
#apply auth
@app.delete("/detail/{id}")
def deleteDataById(id: int, api_key: str = Header()):
    # check api_key
    # benar -> lanjut, salah -> error
    if api_key == None or api_key != password:
        #kasih error
        raise HTTPException(status_code=401, detail="Password salah!")

    df = pd.read_csv('data.csv')

     #filter
    result = df.query(f"id =={id}")

    #cek apakah hasil filter ada isinya
    #ada -> lanjut, gaada -> error
    if result.empty :
        #error
        raise HTTPException(status_code=404, detail="Data tidak ditemukan!")

    # delete -> exclude id yang ada di parameter
    df = df.query(f"id !={id}")

    #update dataset -> replace dataset yg lama dengan yg baru
    df.to_csv('data.csv',index=False)

    return {
        "message" : "Data berhasil dihapus!"
    }
