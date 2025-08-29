from sqlalchemy.orm import Session
from models.coupon import Coupon
from datetime import datetime, timedelta, timezone
import uuid

"""
data recibida es de la forma:
Creating coupon with data: 
{'users': [{'user_id': '3323802600', 'cluster': 1}, 
{'user_id': '3323802602', 'cluster': 0}, 
{'user_id': '3323802604', 'cluster': 0}],
'cluster_t30_means': {0: 16.374999999999993, 1: 304.0}, 
'number_of_coupons': 3, 'expiration_days': 4, 'percentage_off': 0.4, 'incentive_percentage': 0.8}
"""

def create_coupon(db: Session, coupon_data: dict):
    print("Creating coupon with data:", coupon_data)
    users = coupon_data["users"]
    cluster_t30_means = coupon_data["cluster_t30_means"]
    number_of_coupons = coupon_data["number_of_coupons"]
    expiration_days = coupon_data["expiration_days"]
    percentage_off = coupon_data["percentage_off"]
    incentive_percentage = coupon_data["incentive_percentage"]

    exp_d = datetime.now(timezone.utc).date() + timedelta(days=expiration_days)

    for user in users:
        phone = user["user_id"]
        cluster = user["cluster"]
        cluster_t30_mean = cluster_t30_means.get(cluster, 0.0)

        print(f"exp_d: {exp_d}")
        for _ in range(number_of_coupons):

            coupon = Coupon(
            code = uuid.uuid4().hex[:6],  
            phone=phone,
            expiration_date=exp_d,
            percentage_off=percentage_off,
            is_valid=True,
            incentive_percentage=incentive_percentage,
            amount =cluster_t30_mean * (1 + incentive_percentage)
            )

            print(f"Creating coupon: {coupon.code} for phone: {phone} with amount: {coupon.amount}")
            
        db.add(coupon)
    db.commit()

def invalidate_all_coupons(db: Session):
    try:
        updated_rows = db.query(Coupon).filter(Coupon.is_valid == True).update({"is_valid": False, "updated_at": datetime.now(timezone.utc)})
        db.commit()
        print(f"Invalidated {updated_rows} coupons.")
    except Exception as e:
        db.rollback()
        print(f"Error invalidating coupons: {e}")





