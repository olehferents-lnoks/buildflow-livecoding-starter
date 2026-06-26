import { Layout, Typography } from "antd";
import TaskList from "./components/TaskList";

const { Header, Content } = Layout;

export default function App() {
  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Header>
        <Typography.Title level={3} style={{ color: "#fff", margin: "14px 0" }}>
          BuildFlow — Project Tasks
        </Typography.Title>
      </Header>
      <Content
        style={{ padding: 24, width: "100%", maxWidth: 1000, margin: "0 auto" }}
      >
        <TaskList />
      </Content>
    </Layout>
  );
}
