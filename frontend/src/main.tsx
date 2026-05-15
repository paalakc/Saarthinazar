import React from "react";
import ReactDOM from "react-dom/client";

import {
  RouterProvider
} from "react-router-dom";

import { router } from "./app/routes";

import "./styles/index.css";

// ✅ Add this import
import { RoleProvider } from "./app/context/RoleContext";

ReactDOM.createRoot(
  document.getElementById("root")!
).render(
  <React.StrictMode>
    <RoleProvider>                    {/* ✅ Add this wrapper */}
      <RouterProvider router={router} />
    </RoleProvider>
  </React.StrictMode>
);