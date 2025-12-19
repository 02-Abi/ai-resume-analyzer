const uploadResume = async () => {
  const formData = new FormData();
  formData.append("file", file);

  const res = await API.post("resumes/upload/", formData);
  setSkills(res.data.skills);
};
