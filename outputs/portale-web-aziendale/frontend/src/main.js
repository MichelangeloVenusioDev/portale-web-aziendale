import { createApp } from "vue";
import { createRouter, createWebHistory } from "vue-router";
import App from "./App.vue";
import DashboardView from "./views/DashboardView.vue";
import PortalView from "./views/PortalView.vue";
import ProjectsView from "./views/ProjectsView.vue";
import RegisterView from "./views/RegisterView.vue";
import WorkflowView from "./views/WorkflowView.vue";
import "./assets/styles.css";

const routes = [
  { path: "/", component: DashboardView },
  { path: "/portal", component: PortalView },
  { path: "/projects", component: ProjectsView },
  { path: "/register", component: RegisterView },
  { path: "/workflow", component: WorkflowView },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

createApp(App).use(router).mount("#app");

