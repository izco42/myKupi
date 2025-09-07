import api from './axios';

export async function redeemCoupon(code: string) {
  try {
    const response = await api.post('/coupons/coupon', {
      code
    });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export async function undoRedeemCoupon(code: string) {
  try {
    const response = await api.post('/coupons/coupon/undo', {
      code
    });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export async function getCoupon(code: string) {
  try {
    const response = await api.get('/coupons/coupon', {
      params: { code }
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
