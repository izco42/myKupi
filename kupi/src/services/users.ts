import api from "./axios";


export const getUserByPhone = async (phone: string) => {
  try {
    const response = await api.post("users/user/get-by-phone", { phone });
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

export const deactivateUser = async (phone: string) => {
  try {
    const response = await api.post("users/user/deactivate", { phone });
    return response.data;
  } catch (error : any) {
    throw error.response?.data || error;
  }
};

export const activateUser = async (phone: string) => {
  try {
    const response = await api.post("users/user/activate", { phone });
    return response.data;
  } catch (error : any) {
    throw error.response?.data || error;
  }
};


