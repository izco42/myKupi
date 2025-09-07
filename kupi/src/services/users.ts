import api from "./axios";



export const getUserByCustomerCode = async (customer_code: string) => {
  try {
    const response = await api.post("users/user/get-by-code", { customer_code });
    return response.data;
  } catch (error : any) {
    throw error.response?.data || error;
  }
};

export const getAllUsers = async () => {
  try {
    const response = await api.get("users/users");
    return response.data;
  } catch (error : any) {
    throw error.response?.data || error;
  }
};


export const deactivateUser = async (customer_code: string) => {
  try {
    const response = await api.post("users/user/deactivate", { customer_code });
    return response.data;
  } catch (error : any) {
    throw error.response?.data || error;
  }
};

export const activateUser = async (customer_code: string) => {
  try {
    const response = await api.post("users/user/activate", { customer_code });
    return response.data;
  } catch (error : any) {
    throw error.response?.data || error;
  }
};


