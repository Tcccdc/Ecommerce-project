import axios from "axios";

const request = axios.create({
  baseURL: "http://127.0.0.1:5001/api", // Flask 后端地址
  timeout: 5000,
});

export default request;
