import { useEffect, useState } from 'react'
import { Alert, Card, Descriptions, Layout, Spin, Tag, Typography } from 'antd'
import { HeartFilled } from '@ant-design/icons'
import axios from 'axios'
import './App.css'

const { Header, Content } = Layout

interface HealthData {
  status: string
  timestamp: string
  database: string
  llmModel: string
  llmConfigured: boolean
}

function App() {
  const [data, setData] = useState<HealthData | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    axios
      .get<{ code: number; message: string; data: HealthData }>('/api/system/health')
      .then((res) => setData(res.data.data))
      .catch((err) => setError(err.message))
  }, [])

  return (
    <Layout className="app-layout">
      <Header className="app-header">
        <HeartFilled className="app-logo" />
        <Typography.Title level={4} className="app-title">
          健康管理辅助诊疗系统
        </Typography.Title>
      </Header>
      <Content className="app-content">
        <Card title="环境自检" className="health-card">
          {error && <Alert type="error" showIcon message="后端连接失败" description={error} />}
          {!error && !data && <Spin tip="正在检测后端..." />}
          {data && (
            <Descriptions column={1} bordered size="middle">
              <Descriptions.Item label="后端服务">
                <Tag color={data.status === 'UP' ? 'green' : 'orange'}>{data.status}</Tag>
              </Descriptions.Item>
              <Descriptions.Item label="MySQL 数据库">
                <Tag color={data.database.startsWith('UP') ? 'green' : 'red'}>{data.database}</Tag>
              </Descriptions.Item>
              <Descriptions.Item label="大模型">{data.llmModel}</Descriptions.Item>
              <Descriptions.Item label="大模型密钥">
                <Tag color={data.llmConfigured ? 'green' : 'orange'}>
                  {data.llmConfigured ? '已配置' : '未配置（LLM_API_KEY）'}
                </Tag>
              </Descriptions.Item>
              <Descriptions.Item label="检测时间">{data.timestamp}</Descriptions.Item>
            </Descriptions>
          )}
        </Card>
      </Content>
    </Layout>
  )
}

export default App
