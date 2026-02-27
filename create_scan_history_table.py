from models.database import engine, Base
from models.ingredient import ScanHistory

# Create the scan_history table
Base.metadata.create_all(bind=engine)

print("✅ Scan history table created successfully!")