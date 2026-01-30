import firebase_admin
from firebase_admin import credentials, storage

# Initialize Firebase
cred = credentials.Certificate("../firebasekey.json")
firebase_admin.initialize_app(cred, {
    'storageBucket': 'mlops-mini-project.appspot.com'
})

bucket = storage.bucket()

# Upload dataset file
blob = bucket.blob("datasets/creditcard.csv")  
blob.upload_from_filename("../data/creditcard.csv")

print("Dataset uploaded to Firebase Storage successfully!")
