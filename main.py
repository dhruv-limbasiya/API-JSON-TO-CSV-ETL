import pandas as pd
import logging as log
import requests

log.basicConfig(
    filename="./logs/etl.log",
    level=log.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def extract():
    log.info("Starting data extraction")
    response = requests.get("https://fakestoreapi.com/users").json()
    log.info(f"Dataset loaded successfully with {len(response)} rows")
    return response

def transform(response):
    
    log.info("Starting transformation")
    clean_data = []

    for user in response:
        row = {
            "id" : user["id"],
            "email": user["email"],
            "username": user["username"],
            "firstname": user["name"]["firstname"],
            "lastname": user["name"]["lastname"],
            "city": user["address"]["city"],
            "street": user["address"]["street"],
            "street_number": user["address"]["number"],
            "zipcode": user["address"]["zipcode"],
            "latitude": user["address"]["geolocation"]["lat"],
            "longitude": user["address"]["geolocation"]["long"],
            "phone": user["phone"]
        }
        
        log.info("creating row.")
        
        clean_data.append(row)
        
        log.info("data added.")
        log.info("Transformation completed")
        
    return clean_data
    

def load(clean_data):
    log.info("Saving cleaned dataset")
    df = pd.DataFrame(clean_data)

    df.to_csv("./data/cleaned/cleaned_user.txt", index=False)
    log.info("Cleaned dataset saved successfully")
    
def main():
    log.info("ETL pipeline started")
    df = extract()
    df = transform(df)
    df = load(df)
        
    log.info("ETL pipeline completed")
    
if __name__ == "__main__":
    main()