# from fastapi import FastAPI
# import requests
# from concurrent.futures import ThreadPoolExecutor, as_completed
# import time
# import uvicorn

# app = FastAPI()

# BASE_URL = "https://jsonplaceholder.typicode.com"


# async def fetch(url: str):
#     try:
#         response = requests.get(url, timeout=5)
#         response.raise_for_status()
#         return response.json()
#     except Exception:
#         return None


# @app.get("/user-dashboard/{user_id}")
# async def user_dashboard(user_id: int):
#     start_time = time.time()

#     urls = {
#         "profile": f"{BASE_URL}/users/{user_id}",
#         "posts": f"{BASE_URL}/users/{user_id}/posts",
#         "albums": f"{BASE_URL}/users/{user_id}/albums",
#         "photos": f"{BASE_URL}/photos?userId={user_id}&_limit=10",
#     }

#     results = {}

#     with ThreadPoolExecutor(max_workers=4) as executor:
#         future_to_key = {executor.submit(fetch, url): key for key, url in urls.items()}
#         for future in as_completed(future_to_key):
#             key = future_to_key[future]
#             results[key] = future.result()

#     statistics = {
#         "posts_count": len(results["posts"]) if results["posts"] else None,
#         "albums_count": len(results["albums"]) if results["albums"] else None,
#         "photos_count": len(results["photos"]) if results["photos"] else None,
#     }

#     execution_time = round(time.time() - start_time, 3)

#     return {
#         "user_id": user_id,
#         "profile": results["profile"],
#         "posts": results["posts"],
#         "albums": results["albums"],
#         "photos": results["photos"],
#         "statistics": statistics,
#         "execution_time_sec": execution_time
#     }


# if __name__ == "__main__":
#     uvicorn.run("main:app")
