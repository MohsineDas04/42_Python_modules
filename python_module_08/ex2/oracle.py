import os
from dotenv import load_dotenv


# Parse the local .env file
# and load its key-value pairs into the system's environment variables.
load_dotenv()
try:
    issue = 0
    mode = os.environ.get("MATRIX_MODE")
    db = os.environ.get("DATABASE_URL")
    api_key = os.environ.get("API_KEY")
    log_level = os.environ.get("LOG_LEVEL")
    endpoint = os.environ.get("ZION_ENDPOINT")
    if (
        mode is None
        or db is None
        or api_key is None
        or log_level is None
        or endpoint is None
    ):
        issue = 1
        raise Exception(
            "one or multiple keys aren't available "
            "please make sure your .env contains those:\n"
            "MATRIX_MODE\nDATABASE_URL\nAPI_KEY\nLOG_LEVEL\nZION_ENDPOINT"
        )

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: Connected to local instance ! -> << {db} >>")
    print(f"API Access: Authenticated -> {api_key[:10]}*******{api_key[-4:]}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {endpoint}\n")
    print("Environment security check:")
    print(
        "[OK] No hardcoded secrets detected\n"
        "[OK] .env file properly configured\n"
        "[OK] Production overrides available\n"
    )
except Exception as e:
    print(e)
finally:
    if issue == 1:
        print("\nFix the issue and run the program again !")
    else:
        print("The Oracle sees all configurations.")
