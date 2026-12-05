import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # Project root, independent of where Jupyter started
PROC = ROOT / "data" / "processed"
MODELS = ROOT / "models"
RESULTS = ROOT / "results"

BATCH_SIZE = 10000
RANDOM_SEED = 42
TEST_SIZE, VAL_SIZE = 0.10, 0.10

# Column roles for each variable
COLUMN_ROLES = {
    "user_id": "drop", 
    "age": "profile",
    "gender": "profile",
    "country": "profile",
    "urban_rural": "profile",
    "income_level": "profile",
    "employment_status": "profile",
    "education_level": "profile",
    "relationship_status": "profile",
    "has_children": "profile",
    "household_size": "profile",
    "occupation": "profile",
    "ethnicity": "profile",
    "language_preference": "profile",
    "device_type": "profile",
    "weekly_purchases": "cluster",
    "monthly_spend": "cluster",
    "cart_abandonment_rate": "cluster",
    "review_writing_frequency": "cluster",
    "average_order_value": "cluster",
    "preferred_payment_method": "profile",
    "coupon_usage_frequency": "cluster",
    "loyalty_program_member": "holdout",
    "referral_count": "cluster",
    "product_category_preference": "profile",
    "shopping_time_of_day": "profile",
    "weekend_shopper": "profile",
    "impulse_purchases_per_month": "cluster",
    "browse_to_buy_ratio": "cluster",
    "return_frequency": "exclude",
    "budgeting_style": "exclude",
    "brand_loyalty_score": "holdout",
    "impulse_buying_score": "cluster",
    "environmental_consciousness": "profile",
    "health_conscious_shopping": "profile",
    "travel_frequency": "exclude",
    "hobby_count": "exclude",
    "social_media_influence_score": "cluster",
    "reading_habits": "exclude",
    "exercise_frequency": "exclude",
    "stress_from_financial_decisions": "exclude",
    "overall_stress_level": "exclude",
    "sleep_quality": "exclude",
    "physical_activity_level": "exclude",
    "mental_health_score": "exclude",
    "daily_session_time_minutes": "cluster",
    "product_views_per_day": "cluster",
    "ad_views_per_day": "cluster",
    "ad_clicks_per_day": "cluster",
    "wishlist_items_count": "cluster",
    "cart_items_average": "cluster",
    "checkout_abandonments_per_month": "cluster",
    "purchase_conversion_rate": "cluster",
    "app_usage_frequency": "cluster",
    "notification_response_rate": "cluster",
    "account_age_months": "cluster",
    "last_purchase_date": "exclude",
    "social_sharing_frequency": "cluster",
    "premium_subscription": "holdout",
    "return_rate": "cluster",
    "recency_days": "cluster"
}

# Updated column roles for each variable
UPDATED_COLUMN_ROLES = {
    "user_id": "drop", 
    "age": "profile",
    "gender": "profile",
    "country": "profile",
    "urban_rural": "profile",
    "income_level": "profile",
    "employment_status": "profile",
    "education_level": "profile",
    "relationship_status": "profile",
    "has_children": "profile",
    "household_size": "profile",
    "occupation": "profile",
    "ethnicity": "profile",
    "language_preference": "profile",
    "device_type": "profile",
    "weekly_purchases": "cluster",
    "monthly_spend": "cluster",
    "cart_abandonment_rate": "cluster",
    "review_writing_frequency": "cluster",
    "average_order_value": "cluster",
    "preferred_payment_method": "profile",
    "coupon_usage_frequency": "cluster",
    "loyalty_program_member": "holdout",
    "referral_count": "cluster",
    "product_category_preference": "profile",
    "shopping_time_of_day": "profile",
    "weekend_shopper": "profile",
    "impulse_purchases_per_month": "component",
    "browse_to_buy_ratio": "cluster",
    "return_frequency": "exclude",
    "budgeting_style": "exclude",
    "brand_loyalty_score": "holdout",
    "impulse_buying_score": "component",
    "environmental_consciousness": "profile",
    "health_conscious_shopping": "profile",
    "travel_frequency": "exclude",
    "hobby_count": "exclude",
    "social_media_influence_score": "cluster",
    "reading_habits": "exclude",
    "exercise_frequency": "exclude",
    "stress_from_financial_decisions": "exclude",
    "overall_stress_level": "exclude",
    "sleep_quality": "exclude",
    "physical_activity_level": "exclude",
    "mental_health_score": "exclude",
    "daily_session_time_minutes": "cluster",
    "product_views_per_day": "cluster",
    "ad_views_per_day": "cluster",
    "ad_clicks_per_day": "cluster",
    "wishlist_items_count": "cluster",
    "cart_items_average": "cluster",
    "checkout_abandonments_per_month": "cluster",
    "purchase_conversion_rate": "cluster",
    "app_usage_frequency": "cluster",
    "notification_response_rate": "cluster",
    "account_age_months": "cluster",
    "last_purchase_date": "exclude",
    "social_sharing_frequency": "cluster",
    "premium_subscription": "holdout",
    "return_rate": "cluster",
    "recency_days": "cluster"
}

# Derive each feature from each column role
def columns(dictionary, role):
    '''
    Derive features from a data dictionary based on its assigned role.

    Params:
    dictionary (dict): Data dictionary containing feature and role
    role (str): Type of role assigned to a column from the dictionary
    '''
    return [c for c, r in dictionary.items() if r == role]