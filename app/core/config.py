from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_SECONDS = int(os.getenv("ACCESS_TOKEN_EXPIRE_SECONDS", 86400))

# Supabase Configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")  # Publishable key (anon/public key)
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")  # Service role key for server-side (bypasses RLS)
SUPABASE_BUCKET_NAME = os.getenv("SUPABASE_BUCKET_NAME", "user-pdfs")  # Default bucket name
SUPABASE_BUCKET_URL = os.getenv("SUPABASE_BUCKET_URL")  # S3-compatible bucket URL
SUPABASE_REGION = os.getenv("SUPABASE_REGION", "ap-southeast-1")  # Storage region
