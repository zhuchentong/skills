# Table Render 高级用法

## 目录

- [与 RequestPlugin 配合使用](#与-requestplugin-配合使用)
- [表单集成](#表单集成)
- [预览与编辑](#预览与编辑)
- [自定义列渲染器](#自定义列渲染器)
- [性能优化](#性能优化)
- [手动触发加载](#手动触发加载)

## 与 RequestPlugin 配合使用

### RequestPlugin 接口

table-render 的 `page` 和 `sort` 参数实现了 `@gopowerteam/request` 提供的 `RequestPlugin` 接口，可以与项目中自定义的 RequestPlugin 配合使用。

**核心概念**：
- `page` 和 `sort` 对象既是分页/排序配置，也是 `RequestPlugin`
- 可以直接传递给 Service 方法（Service 使用 `@gopowerteam/request`）
- Service 会自动调用 `before` 和 `after` 钩子
- 可以与项目自定义的 RequestPlugin 组合使用

**RequestPlugin 接口定义**：
```typescript
interface RequestPlugin {
  before?: (options: RequestSendOptions) => void
  after?: (response: AdapterResponse) => void
  catch?: (error: Error) => void
}
```

### 基础用法

```typescript
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const dataLoad = defineTableLoad(({ form, page, sort, update }) => {
  // 方式 1: 同时使用 page 和 sort
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
  
  // 方式 2: 只使用 page
  employeeService.queryEmployee(form, page ? [page!] : [])
    .then(({ content }) => update(content!))
  
  // 方式 3: 只使用 sort
  employeeService.queryEmployee(form, sort ? [sort!] : [])
    .then(({ content }) => update(content!))
})
```

**说明**：
- `[page!, sort!]` - 将 page 和 sort 作为插件数组传递
- `.filter(Boolean)` - 过滤掉 undefined 值（当 pageable 或 sortable 未启用时）
- `{ content }` - 从分页响应中提取数据列表
- `update(content!)` - 更新表格数据

### 项目自定义 RequestPlugin

项目在 `src/bootstrap/extends/http/` 目录下提供了多个自定义 RequestPlugin：

#### PageService
**路径**: `src/bootstrap/extends/http/page.service.ts`

**功能**:
- `before` 钩子：将 `pageIndex` 和 `pageSize` 添加到请求参数
- `after` 钩子：从响应中提取 `totalElements` 并设置 `page.total`

**示例**:
```typescript
const pageService = new PageService(1, 10)  // pageIndex: 1, pageSize: 10
// 在 before 钩子中自动添加 { page: 0, size: 10 } 到请求
// 在 after 钩子中自动设置 pageService.total = response.data.totalElements
```

#### SortService
**路径**: `src/bootstrap/extends/http/sort.service.ts`

**功能**:
- `before` 钩子：将排序信息添加到请求参数
- 支持多字段排序

**示例**:
```typescript
const sortService = new SortService({ name: 'asc', age: 'desc' })
// 在 before 钩子中自动添加 { sort: ['name,asc', 'age,desc'] } 到请求
```

#### LoadingService
**路径**: `src/bootstrap/extends/http/loading.service.ts`

**功能**:
- `before` 钩子：显示加载状态
- `after` / `catch` 钩子：隐藏加载状态
- 支持最小任务计数

**示例**:
```typescript
const loadingService = new LoadingService({ showLoading: true })
// 自动显示/隐藏 loading 动画
```

#### 其他 RequestPlugin
- `ParamsService` - 处理通用参数
- `TokenService` - 处理认证令牌

### 自动处理机制

当 `page` 作为 `RequestPlugin` 传递时，Service 会自动：

1. **请求前（before 钩子）**：
   ```typescript
   // PageService 的 before 钩子
   before(options: RequestSendOptions) {
     options.paramsQuery = {
       ...options.paramsQuery,
       page: this.pageIndex - 1,  // 转换为后端格式（0-based）
       size: this.pageSize
     }
   }
   ```

2. **请求后（after 钩子）**：
   ```typescript
   // PageService 的 after 钩子
   after(response: AdapterResponse) {
     this.total = response.data?.totalElements  // 自动设置总数
   }
   ```

因此，你**不需要**手动设置 `page.total`。

### 完整示例

```vue
<script setup lang="ts">
import { useRequest } from 'virtual:request'

// 1. 获取 Service 实例
const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

// 2. 定义列配置（支持排序）
const columns = defineColumns([
  { key: 'name', title: '姓名', sortable: 'asc' },
  { key: 'jobNumber', title: '工号' },
  { key: 'department', title: '部门' }
])

// 3. 定义数据加载（直接传递 page 和 sort 作为 RequestPlugin）
const dataLoad = defineTableLoad(({ form, page, sort, update }) =>
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
)
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    pageable
  />
</template>
```

### 多个 RequestPlugin 组合

可以同时使用多个 `RequestPlugin`：

```typescript
import { LoadingService } from '@/bootstrap/extends/http/loading.service'

const dataLoad = defineTableLoad(({ form, page, sort, update }) => {
  // 组合多个 RequestPlugin
  const plugins = [
    page!,           // 分页插件
    sort!,           // 排序插件
    new LoadingService({ showLoading: true })  // 加载状态插件
  ].filter(Boolean)
  
  employeeService.queryEmployee(form, plugins)
    .then(({ content }) => update(content!))
})
```

### 与通用方式的对比

#### ❌ 通用方式（不推荐）

```typescript
const dataLoad = defineTableLoad(async ({ form, page, update }) => {
  // 手动构建请求
  const response = await fetch('/api/data', {
    method: 'POST',
    body: JSON.stringify({
      ...form,
      pageIndex: page?.pageIndex,
      pageSize: page?.pageSize
    })
  })
  
  const { data, total } = await response.json()
  
  // 手动设置 total
  if (page) {
    page.total = total
  }
  
  update(data)
})
```

**问题**：
- 需要手动处理分页参数
- 需要手动设置 `page.total`
- 需要手动处理错误
- 代码冗长，容易出错
- 没有统一的加载状态管理

#### ✅ 项目推荐方式

```typescript
import { useRequest } from 'virtual:request'

const service = useRequest(({ DsoService }) => DsoService.EmployeeService)

const dataLoad = defineTableLoad(({ form, page, sort, update }) =>
  service.query(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
)
```

**优点**：
- ✅ 自动处理分页参数（before 钩子）
- ✅ 自动设置 `page.total`（after 钩子）
- ✅ 自动处理错误（catch 钩子）
- ✅ 代码简洁，不易出错
- ✅ 符合项目规范
- ✅ 可以组合多个 RequestPlugin

### 注意事项

1. **过滤 undefined**：
   ```typescript
   // ✅ 正确
   [page!, sort!].filter(Boolean)
   
   // ❌ 错误（可能传递 undefined）
   [page!, sort!]
   ```

2. **响应格式**：
   - Service 方法应返回分页格式：`{ content: [], totalElements: 0 }`
   - `content` 是数据列表
   - `totalElements` 是总记录数

3. **类型安全**：
   ```typescript
   // 使用 TypeScript 类型
   const dataLoad = defineTableLoad<Employee>(
     ({ form, page, sort, update }) => /* ... */
   )
   ```

4. **PageService 的页码转换**：
   - table-render 使用 1-based 页码（pageIndex 从 1 开始）
   - PageService 会自动转换为 0-based（发送给后端的 page 从 0 开始）
   - 无需手动处理

### 常见问题

**Q: 为什么不需要手动设置 page.total？**

A: 当 `page` 作为 `RequestPlugin` 传递给 Service 时，PageService 的 `after` 钩子会自动从响应中提取 `totalElements` 并设置 `page.total`。

**Q: 如果只需要分页，不需要排序怎么办？**

A: 只传递 `page` 插件：
```typescript
service.query(form, page ? [page!] : [])
```

**Q: 如何组合多个 RequestPlugin？**

A: 将所有插件放入数组：
```typescript
const plugins = [page!, sort!, new LoadingService()].filter(Boolean)
service.query(form, plugins)
```

**Q: 如果 Service 方法不支持 RequestPlugin 怎么办？**

A: 使用通用方式手动处理，或联系后端开发人员添加 RequestPlugin 支持。大多数项目 Service 都支持 RequestPlugin。

**Q: PageService 的页码从 0 还是 1 开始？**

A: table-render 的 `pageIndex` 从 1 开始（1-based），PageService 会自动转换为从 0 开始（0-based）发送给后端。无需手动处理。

## 表单集成

table-render 与 form-render 无缝集成，提供强大的搜索功能。

### 简单搜索（列配置）

在列配置中添加 `form: true`：

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名',
    form: true // 自动生成搜索框
  },
  {
    key: 'status',
    title: '状态',
    form: {
      render: r => r.select({ options: statusMap })
    }
  }
])
```

### 复杂搜索（自定义表单）

使用 `defineForm` 定义独立的搜索表单：

```vue
<script setup lang="ts">
import { defineForm } from '@gopowerteam/form-render'

const searchForm = defineForm([
  {
    key: 'keyword',
    title: '关键词',
    render: r => r.input({ placeholder: '搜索姓名或邮箱' })
  },
  {
    key: 'status',
    title: '状态',
    render: r => r.select({
      options: new Map([
        ['active', '启用'],
        ['inactive', '禁用']
      ])
    })
  },
  {
    key: 'department',
    title: '部门',
    render: r => r.treeSelect({
      options: departmentTree,
      multiple: true
    })
  },
  {
    key: 'dateRange',
    title: '创建时间',
    render: r => r.dateRange()
  }
])
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :form="searchForm"
    :data-load="dataLoad"
  />
</template>
```

### 表单布局

```vue
<TableRender
  :form="searchForm"
  :form-options="{
    minWidth: 300,      // 每项最小宽度
    columns: 3,         // 每行显示3项
    labelAlign: 'left', // 标签对齐方式
    labelWidth: 100     // 标签宽度
  }"
/>
```

## 预览与编辑

table-render 内置了数据预览和编辑功能，无需手动管理弹窗。

### 数据预览

```typescript
const table = useTable('table')

// 方式1: 通过 key 预览
function handlePreview1(record: any) {
  table.value.preview({
    key: record.id, // 使用 row-key 对应的值
    title: '用户详情',
    mode: 'drawer' // 'dialog' | 'drawer'
  })
}

// 方式2: 通过 record 预览
function handlePreview2(record: any) {
  table.value.preview({
    record,
    title: '用户详情'
  })
}
```

### 数据编辑

```typescript
const table = useTable('table')

async function handleEdit(record: any) {
  const result = await table.value.edit({
    key: record.id,
    form: editForm, // 编辑表单配置
    title: '编辑用户',
    mode: 'drawer',
    onSubmit: async (data) => {
      // 提交数据
      await updateUser(data)
      
      // 返回 true 关闭对话框并刷新表格
      return true
      
      // 返回 false 或不返回，保持对话框打开
      // return false
    }
  })
  
  // 编辑完成后的回调
  console.log('编辑结果：', result)
}
```

### 编辑表单配置

```typescript
const editForm = defineForm([
  {
    key: 'name',
    title: '姓名',
    rules: [{ required: true, message: '请输入姓名' }],
    render: r => r.input()
  },
  {
    key: 'email',
    title: '邮箱',
    rules: [{ type: 'email', message: '邮箱格式不正确' }],
    render: r => r.input()
  },
  {
    key: 'status',
    title: '状态',
    render: r => r.select({
      options: new Map([
        ['active', '启用'],
        ['inactive', '禁用']
      ])
    })
  }
])
```

### 自定义预览/编辑列

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名'
  },
  {
    key: 'actions',
    title: '操作',
    render: r => r.dropdown({
      content: '操作',
      options: [
        {
          content: '查看',
          onClick: (record) => {
            table.value.preview({ key: record.id })
          }
        },
        {
          content: '编辑',
          onClick: (record) => {
            table.value.edit({
              key: record.id,
              form: editForm,
              onSubmit: async (data) => {
                await updateUser(data)
                return true
              }
            })
          }
        }
      ]
    })
  }
])
```

## 自定义列渲染器

### 使用 JSX 自定义渲染

```tsx
{
  key: 'user',
  title: '用户信息',
  render: r => r.render((record) => {
    return (
      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
        <img 
          src={record.avatar} 
          style={{ width: 40, height: 40, borderRadius: '50%' }} 
        />
        <div>
          <div style={{ fontWeight: 'bold', fontSize: 14 }}>
            {record.name}
          </div>
          <div style={{ fontSize: 12, color: '#999' }}>
            {record.email}
          </div>
        </div>
      </div>
    )
  })
}
```

### 复杂组件渲染

```tsx
{
  key: 'status',
  title: '状态',
  render: r => r.render((record) => {
    const statusConfig = {
      active: { color: '#52c41a', text: '启用' },
      inactive: { color: '#999', text: '禁用' },
      pending: { color: '#faad14', text: '待审核' }
    }
    
    const config = statusConfig[record.status]
    
    return (
      <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
        <div 
          style={{ 
            width: 6, 
            height: 6, 
            borderRadius: '50%', 
            backgroundColor: config.color 
          }} 
        />
        <span>{config.text}</span>
      </div>
    )
  })
}
```

## 性能优化

### 虚拟滚动

适用于大数据量场景（> 1000 行）：

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  virtual-list
  :height="600"
/>
```

### 服务端分页

避免一次性加载所有数据：

```typescript
const dataLoad = defineTableLoad(async ({ page, update }) => {
  const { data, total } = await fetchUsers({
    pageIndex: page.pageIndex,
    pageSize: page.pageSize
  })
  
  if (page) page.total = total
  update(data)
})
```

### 禁用列宽拖拽

减少不必要的重新渲染：

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  :grabbable="false"
/>
```

### 减少响应式数据

避免在渲染器中使用复杂的计算：

```typescript
// ❌ 不好：每次渲染都计算
render: r => r.render((record) => {
  const result = heavyCalculation(record)
  return <span>{result}</span>
})

// ✅ 好：使用 formatter 预计算
{
  key: 'value',
  title: '值',
  formatter: (record) => heavyCalculation(record),
  render: r => r.text()
}
```

## 手动触发加载

### 禁用自动加载

```vue
<script setup lang="ts">
const table = useTable('table')

onMounted(() => {
  // 手动触发加载
  table.value.reload()
})
</script>

<template>
  <TableRender
    ref="table"
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    :auto-load="false"
  />
</template>
```

### 条件加载

```typescript
const table = useTable('table')

watch(someCondition, (newVal) => {
  if (newVal) {
    table.value.reload()
  }
})
```

### 重置并加载

```typescript
// 重置分页、排序、筛选条件，然后重新加载
table.value.reload({ reset: true })
```

### 访问当前数据

```typescript
const table = useTable('table')

// 获取当前表格数据
const currentData = table.value.tableSource

// 获取当前表单数据
const currentForm = table.value.formSource
```
