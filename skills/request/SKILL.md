---
name: request
description: 项目网络请求库 @gopowerteam/request 使用指南。**必须使用此 skill 的场景**：调用后端 API、获取数据、上传文件、分页查询、使用 COS、登录认证等任何网络请求操作。当用户提到 useRequest、API、HTTP、请求、分页、上传、COS、获取数据时触发。**关键**：项目已有生成的 Service 类，不要自己创建新的请求类。
---

# Request 网络请求

> **核心原则**：使用 `useRequest` 获取已生成的 Service，> 不要自己创建请求类，不要直接使用 `RequestService`。

## 快速模板

```typescript
import { useRequest } from 'virtual:request'
import { PageService } from '@/bootstrap/extends/http/page.service'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

// 基础调用
const result = await employeeService.queryEmployee({ name: '张三' })

// 分页调用
const page = new PageService(1, 10)
const result = await employeeService.queryEmployee({}, [page])
```

## 服务命名空间

| 命名空间 | 说明 |
|---------|------|
| `DsoService` | 组织架构（员工、部门、角色、认证） |
| `FileService` | 文件服务（COS、OBS） |
| `WxworkService` | 企业微信 |
| `DingtalkService` | 钉钉 |
| `EkyAdapterService` | EKY 适配 |
| `MallService` | 商城 |

## 内置插件

| 插件 | 用途 | 示例 |
|------|------|------|
| `PageService` | 分页 | `new PageService(1, 10)` |
| `SortService` | 排序 | `new SortService({ name: 'asc' })` |
| `LoadingService` | 加载状态 | `new LoadingService({ showLoading: true })` |
| `ParamsService` | 参数注入 | `new ParamsService({ branchId })` |

## 重要约束

### ✅ 正确做法

```typescript
// 使用 useRequest 获取服务
const service = useRequest(({ DsoService }) => DsoService.EmployeeService)

// 使用 PageService 分页
const page = new PageService(1, 10)
await service.queryEmployee({}, [page])
```

### ❌ 避免的错误

```typescript
// ❌ 不要自己创建 Service 类
class MyService {
  private request = RequestService.getInstance()  // 错误
}

// ❌ 不要直接使用 RequestService
const result = RequestService.getInstance().send(...)  // 错误

// ❌ 不要自己定义类型（使用项目中已有的）
interface Employee { ... }  // 错误，应使用 EmployeeResponse
```

## 生成/更新服务

```bash
pnpm update:request
```

> ⚠️ `src/http/` 目录代码自动生成，**只读不可修改**

配置文件：`request.config.ts`

找不到服务时运行更新命令。

## 最佳实践

### 类型自动推断

```typescript
// ✅ 返回类型自动推断
async function getEmployee() {
  return employeeService.queryEmployeeById(['123'])
}

// ❌ 不需要显式声明
async function getEmployee(): Promise<EmployeeResponse[]> {  // 多余
  return employeeService.queryEmployeeById(['123'])
}
```

### 错误处理

```typescript
import { Message } from '@arco-design/web-vue'

try {
  const data = await employeeService.queryEmployee({ name: '张三' })
  return data
}
catch (error) {
  Message.error(error instanceof Error ? error.message : '请求失败')
}
```

### 并发请求

```typescript
const [departments, employees] = await Promise.all([
  departmentService.getAllDepartment(),
  employeeService.queryEmployee({ page: 0, size: 10 }),
])
```

## 详细参考

- [RequestPlugin 详解](references/plugins.md)
- [Service 结构说明](references/service-structure.md)
- [常见使用模式](references/common-patterns.md)
