#import the mongodb library
from pymongo import MongoClient
# to establish the cluster connection
client = MongoClient("mongodb+srv://nannu:Bcs2023065@cluster0.ykzfkmu.mongodb.net/?appName=cluster0")
# to create the database client
eventdb = client["eventdb"]
# create add event collection using database
addevent = eventdb["addevent"]
#insert the event using collection
addevent.insert_one({
    "eventname":"tedx",
    "venue":"barelly",
    "date":"22feb2026",
})
#to insert the multiple events
addevent.insert_many([{
    "eventname":"inveria",
    "venue":"barelly",
    "date":"25feb2026",

}),
{
    "eventname":"placemenbt",
    "venue":"barelly",
    "date":"28feb2026",
}
])
#to delete the single event
addevent.delete_one({"eventname":"tedx"})
#update the single event
addevent.update_one({"eventname":"tedx"},{"$set":{"date":"22feb2026"}})
#fetchb the event 
for event in addevent.find():
    print(event)
