import uvicorn
from fastapi import FastAPI
from my_project.api import user, region, city, property, property_image, review, auth

store_app = FastAPI()

store_app.include_router(auth.auth_router)
store_app.include_router(user.user_router)
store_app.include_router(region.region_router)
store_app.include_router(city.city_router)
store_app.include_router(property.property_router)
store_app.include_router(property_image.property_image_router)
store_app.include_router(review.review_router)

if __name__ == '__main__':
    uvicorn.run(store_app, host='127.0.0.1', port=8001)