# Service 结构说明

> ⚠️ **重要约束**：`src/http/` 目录下的所有代码由 `@gopowerteam/request-generate` 自动生成，**只读不可修改**。如需自定义请求行为，请扩展 `src/bootstrap/extends/http/` 中的 RequestPlugin。

## Service 类结构

### 基本结构

```typescript
export class EmployeeService {
  private request = RequestService.getInstance()
  private service = 'dso-org-service'  // 服务标识

  // 方法
  public queryEmployee(...) { ... }
}
```

## 参数类型

### paramsPath - 路径参数

URL 路径中的变量，如 `/api/employee/{id}`。

```typescript
// 方法签名
public getEmployee(id: string)

// 调用
await service.getEmployee('123')
// 实际请求: GET /api/employee/123
```

### paramsQuery - 查询参数

URL 中的 `?key=value` 参数。

```typescript
// 方法签名
public queryEmployee(requestQuery: { name?: string; page?: number })

// 调用
await service.queryEmployee({ name: '张三', page: 0 })
// 实际请求: GET /api/employee/query?name=张三&page=0
```

### paramsBody - 请求体参数

POST/PUT 请求的 body 数据。

```typescript
// 方法签名
public login(requestBody: LoginRequest)

// 调用
await service.login({ userId: 'xxx' })
// 实际请求: POST /api/auth/login (body: { userId: 'xxx' })
```

## 方法重载模式

每个 Service 方法支持多种调用方式（需先通过 `useRequest` 获取服务实例）：

```typescript
import { useRequest } from 'virtual:request'
import { PageService } from '@/bootstrap/extends/http/page.service'

const service = useRequest(({ DsoService }) => DsoService.EmployeeService)

// 方式1: 基本调用（返回 Promise）
const result = await service.queryEmployee({ name: '张三' })

// 方式2: 带 Plugin 调用
const result = await service.queryEmployee(
  { name: '张三' },
  [new PageService(1, 10)],
)

// 方式3: 生成 URL（不发送请求）
import { RequestGenerateType } from '@gopowerteam/request'
const url = service.downloadFile(
  { fileId: '123' },
  [],
  { type: RequestGenerateType.URL },
)
```

## 类型定义

### Models 位置

类型定义位于 `src/http/<service-name>/models/`。

```typescript
// 响应类型
import type { EmployeeResponse } from '@/http/dso-service/models/EmployeeResponse'
import type { PageEmployeeResponse } from '@/http/dso-service/models/PageEmployeeResponse'

// 请求参数类型（通常自动推断，无需显式导入）
import type { LoginRequest } from '@/http/dso-service/models/LoginRequest'
```

### Query 参数命名空间

部分 Service 导出了 `RequestQueryParams` 命名空间：

```typescript
export namespace RequestQueryParams {
  export type QueryEmployee = {
    name?: string
    page?: number
    size?: number
  }
}

// 使用
const params: RequestQueryParams.QueryEmployee = { name: '张三' }
```

## 文件结构

```
src/http/
├── dso-service/
│   ├── services/
│   │   ├── AuthService.ts
│   │   ├── EmployeeService.ts
│   │   └── ...
│   └── models/
│       ├── EmployeeResponse.ts
│       ├── LoginRequest.ts
│       └── ...
├── file-service/
├── wxwork-service/
└── ...
```

## 更新请求文件

当后端 API 变更时，运行以下命令更新：

```bash
pnpm update:request
```

配置文件：`request.config.ts`
