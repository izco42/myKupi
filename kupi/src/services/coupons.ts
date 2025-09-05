import api from './axios';

export async function redeemCoupon(code: string, phone: string) {
  try {
    const response = await api.post('/coupons/coupon', {
      code,
      phone
    });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export async function undoRedeemCoupon(code: string, phone: string) {
  try {
    const response = await api.post('/coupons/coupon/undo', {
      code,
      phone
    });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export async function getCoupon(code: string, phone: string) {
  try {
    const response = await api.get('/coupons/coupon', {
      params: { code, phone }
    });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export async function getAllCoupons() {
  try {
    const response = await api.get('/coupons/coupons');
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}
