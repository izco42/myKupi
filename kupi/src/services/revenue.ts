import api from "./axios";

export const getAllRevenue = async () => {
    try {
        const response = await api.get("/revenue/revenue-metrics");
        return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export const getNetGain = async () => {
  try {
    const response = await api.get("/revenue/net-gain");
    return response.data.net_gain;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

export const getRevenueWindows = async (n: number = 38) => {
  try {
    const response = await api.get(`/revenue/revenue-windows?n=${n}`);
    return response.data; // [{date, value}]
  } catch (error: any) {
    throw error.response?.data || error;
  }
}