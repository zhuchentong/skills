# RequestPlugin 详解

RequestPlugin 是请求扩展机制，可以在请求生命周期的不同阶段注入自定义逻辑。

## 生命周期

```typescript
interface RequestPlugin {
  before?(options: RequestSendOptions): void      // 请求前
  after?(response: AdapterResponse): void         // 请求成功后
  catch?(error: any): void                        // 请求失败
}
```

## 内置插件

### TokenService

自动在请求头添加 `X-Token`。

```typescript
import { TokenService } from '@/bootstrap/extends/http/token.service'

// 全局配置（已默认启用）
// 在 http.setup.ts 中配置
```

**源码参考：** `src/bootstrap/extends/http/token.service.ts`

---

### PageService

处理分页参数，自动注入 `page` 和 `size`。

```typescript
import { PageService } from '@/bootstrap/extends/http/page.service'

const page = new PageService(1, 10)  // 第1页，每页10条

// 属性
page.pageIndex      // 当前页（从1开始）
page.pageSize       // 每页数量
page.total          // 总数（请求后自动更新）
page.pageSizeOpts   // 可选：[10, 20, 30, 40, 50]

// 方法
page.reset()        // 重置到第1页

// 使用
const result = await service.query(params, [page])
```

**注意：** 后端分页从 0 开始，PageService 会自动转换。

---

### SortService

处理排序参数。

```typescript
import { SortService } from '@/bootstrap/extends/http/sort.service'

// 初始化排序
const sort = new SortService({ createTime: 'desc', name: 'asc' })

// 方法
sort.update('name', 'asc')    // 更新排序
sort.remove('name')           // 移除排序项
sort.reset()                  // 重置到默认排序
```

---

### LoadingService

管理加载状态，支持显示 loading 弹窗。

```typescript
import { LoadingService } from '@/bootstrap/extends/http/loading.service'

// 配置
const loading = new LoadingService({
  showLoading: true,      // 是否显示 loading 弹窗
  minTaskCount: 1,        // 最小任务数才显示
})

// 属性
loading.value            // 当前 loading 状态（ref）
```

---

### ParamsService

注入额外的查询参数。

```typescript
import { ParamsService } from '@/bootstrap/extends/http/params.service'

// 注入额外参数
const extraParams = new ParamsService({
  branchId: '123',
  status: 'active',
})

const result = await service.query({}, [extraParams])
// 请求会自动带上 branchId 和 status 参数
```

## 自定义插件

```typescript
import type { RequestPlugin, RequestSendOptions, AdapterResponse } from '@gopowerteam/request'

export class CustomPlugin implements RequestPlugin {
  // 请求前 - 可修改请求参数
  before(options: RequestSendOptions) {
    options.headers = { ...options.headers, 'X-Custom': 'value' }
    options.paramsQuery = { ...options.paramsQuery, extra: 'param' }
  }

  // 请求成功后 - 可处理响应数据
  after(response: AdapterResponse) {
    console.log('响应数据:', response.data)
  }

  // 请求失败 - 可处理错误
  catch(error: any) {
    console.error('请求失败:', error)
  }
}
```

## 组合使用

```typescript
import { useRequest } from 'virtual:request'
import { PageService } from '@/bootstrap/extends/http/page.service'
import { SortService } from '@/bootstrap/extends/http/sort.service'
import { LoadingService } from '@/bootstrap/extends/http/loading.service'
import { ParamsService } from '@/bootstrap/extends/http/params.service'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const page = new PageService(1, 20)
const sort = new SortService({ createTime: 'desc' })
const loading = new LoadingService({ showLoading: true })
const params = new ParamsService({ branchId: '123' })

// 传入插件数组（顺序无关）
const result = await employeeService.queryEmployee(
  queryParams,
  [page, sort, loading, params],
)
```
