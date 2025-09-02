import api from './axios';

export async function redeemCoupon(code: string, phone: string) {
  try {
    const response = await api.post('/coupon', {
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
    const response = await api.post('/coupon/undo', {
      code,
      phone
    });
    return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }


}
