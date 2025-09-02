import axios from "axios";

const api = axios.create({
  baseURL: "http://user_service:8000", 
  timeout: 10000,
});

export default api;