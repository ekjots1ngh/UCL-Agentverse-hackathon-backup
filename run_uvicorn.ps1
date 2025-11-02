param(
    [int]$Port = 8000
)

Write-Output "Loading .env (if present) and starting uvicorn on port $Port"
# Ensure python and uvicorn are available in the environment. Use the project's virtualenv/venv if needed.
py -m uvicorn backend.app:app --host 0.0.0.0 --port $Port --reload
