import API from "../api";

const login = async () => {
  const res = await API.post("token/", {
    username,
    password,
  });
  localStorage.setItem("token", res.data.access);
};
