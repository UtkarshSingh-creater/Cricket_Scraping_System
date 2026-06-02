from database.mongodb import matches_collection

matches_collection.insert_one({
    "test": "connection successful"
})

print("Inserted Successfully")