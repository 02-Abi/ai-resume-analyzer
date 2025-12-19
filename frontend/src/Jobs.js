useEffect(() => {
  API.get("jobs/recommend/")
    .then(res => setJobs(res.data));
}, []);
