from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CartItems(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    added_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCartItems(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    added_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: int
    product_id: int
    customer_name: str
    customer_phone: str
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    payment_mode: str
    transaction_id: Optional[str]=None
    payment_status: str
    delivery_address: str
    order_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: int
    product_id: int
    customer_name: str
    customer_phone: str
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    payment_mode: str
    transaction_id: Optional[str]=None
    payment_status: str
    delivery_address: str
    order_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OtpSessions(BaseModel):
    phone_number: str
    otp_code: str
    is_verified: int
    expires_at_dt: Any
    created_at_dt: Optional[Any]=None


class ReadOtpSessions(BaseModel):
    phone_number: str
    otp_code: str
    is_verified: int
    expires_at_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: str
    description: Optional[str]=None
    price: float
    category: str
    stock_quantity: int
    image_url: Optional[str]=None
    specs: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: str
    description: Optional[str]=None
    price: float
    category: str
    stock_quantity: int
    image_url: Optional[str]=None
    specs: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    delivery_address: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    delivery_address: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: str = Field(..., max_length=200)
    description: Optional[str]=None
    price: Any = Field(...)
    category: str = Field(..., max_length=50)
    stock_quantity: int = Field(...)
    image_url: Optional[str]=None
    specs: Optional[str]=None
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=200)
    description: Optional[str]=None
    price: Any = Field(...)
    category: str = Field(..., max_length=50)
    stock_quantity: int = Field(...)
    image_url: Optional[str]=None
    specs: Optional[str]=None
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOtpSessions(BaseModel):
    phone_number: str = Field(..., max_length=15)
    otp_code: str = Field(..., max_length=10)
    is_verified: Union[int, float] = Field(...)
    expires_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOtpSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    phone_number: str = Field(..., max_length=15)
    otp_code: str = Field(..., max_length=10)
    is_verified: Union[int, float] = Field(...)
    expires_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    customer_name: str = Field(..., max_length=100)
    customer_phone: str = Field(..., max_length=15)
    product_name: str = Field(..., max_length=200)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    total_amount: Any = Field(...)
    payment_mode: str = Field(..., max_length=20)
    transaction_id: Optional[str]=None
    payment_status: str = Field(..., max_length=20)
    delivery_address: str = Field(..., max_length=100)
    order_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    customer_name: str = Field(..., max_length=100)
    customer_phone: str = Field(..., max_length=15)
    product_name: str = Field(..., max_length=200)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    total_amount: Any = Field(...)
    payment_mode: str = Field(..., max_length=20)
    transaction_id: Optional[str]=None
    payment_status: str = Field(..., max_length=20)
    delivery_address: str = Field(..., max_length=100)
    order_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    delivery_address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    delivery_address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostCartItems(BaseModel):
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    added_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    added_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOtpSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_otp_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOtpSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_otp_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
