import api from "./axios";

export const getAllMetrics = async () => {
    try {
        const response = await api.get("/metrics/metrics/cluster");
        return response.data;
  } catch (error: any) {
    throw error.response?.data || error;
  }
}

