import React, { useEffect, useState } from "react";
import axios from "axios";

const Dashboard = () => {
  const [stats, setStats] = useState({});
  useEffect(() => {
    axios.get("http://localhost:8080/api/summary").then(res => setStats(res.data));
  }, []);
  return (
    <div className="p-6 bg-gray-100">
      <h1 className="text-2xl font-bold">IEAP Dashboard</h1>
      <p>Employees: {stats.employees}</p>
      <p>Invoices: {stats.invoices}</p>
      <p>Orders: {stats.orders}</p>
    </div>
  );
};
export default Dashboard;
