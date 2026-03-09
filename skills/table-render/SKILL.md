---
name: table-render
description: Vue 3 高性能表格组件 @gopowerteam/table-render 使用指南。使用场景：(1) 创建数据表格、列表页面，(2) 需要分页、排序、筛选功能，(3) 需要行选择、导出、预览/编辑功能，(4) 使用列渲染器展示数据（text、dict、tag、phone、image、currency、date、progress、serial、button、dropdown、render），(5) 配合 form-render 实现搜索表单，(6) 调用 TableRender、defineColumns、defineTableLoad、useTable API。触发词：表格、table、列表、数据展示、分页、排序、搜索、导出、TableRender、defineColumns、defineTableLoad、useTable
---

# Table Render

基于 Vue 3 和 Arco Design Vue 的高性能表格渲染组件。

## 快速开始

### 最小化模板（10 行代码）

```vue
<script setup lang="ts">
import { defineColumns, defineTableLoad, TableRender } from '@gopowerteam/table-render'

const columns = defineColumns([
  { key: 'name', title: '姓名' },
  { key: 'age', title: '年龄' }
])

const dataLoad = defineTableLoad(({ update }) => {
  update([
    { id: 1, name: '张三', age: 28 },
    { id: 2, name: '李四', age: 32 }
  ])
})
</script>

<template>
  <TableRender row-key="id" :columns="columns" :data-load="dataLoad" />
</template>
```

### 关键点

- `row-key="id"` - 必需，数据主键
- `defineColumns()` - 定义列配置
- `defineTableLoad()` - 定义数据加载
- `update(data)` - 更新数据

### 实际项目中的用法

```vue
<script setup lang="ts">
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const columns = defineColumns([
  { key: 'name', title: '姓名' },
  { key: 'jobNumber', title: '工号' }
])

const dataLoad = defineTableLoad(({ form, page, sort, update }) =>
  // page 和 sort 作为 RequestPlugin 传递
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
)
</script>

<template>
  <TableRender row-key="id" :columns="columns" :data-load="dataLoad" pageable />
</template>
```

**关键点**：
- `page` 和 `sort` 参数实现了 `RequestPlugin` 接口
- Service 会自动调用 `before` 和 `after` 钩子处理分页和排序
- 无需手动设置 `page.total`
- 使用 `filter(Boolean)` 过滤 undefined 值

## 常见任务

### 1. 添加分页

```vue
<script setup lang="ts">
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const dataLoad = defineTableLoad(({ form, page, sort, update }) =>
  // 直接将 page 和 sort 作为 RequestPlugin 传递
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
)
</script>

<template>
  <TableRender row-key="id" :columns="columns" :data-load="dataLoad" pageable />
</template>
```

**说明**：
- `page` 和 `sort` 参数实现了 `RequestPlugin` 接口
- Service 会自动调用 `before` 和 `after` 钩子处理分页
- 无需手动设置 `page.total`（Service 的 `after` 钩子会自动处理）
- 使用 `filter(Boolean)` 过滤 undefined 值

### 2. 添加搜索

```vue
<script setup lang="ts">
import { defineForm } from '@gopowerteam/form-render'
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const searchForm = defineForm([
  { key: 'name', title: '姓名', render: r => r.input() },
  { key: 'status', title: '状态', render: r => r.select({
    options: new Map([['active', '启用'], ['inactive', '禁用']])
  })}
])

const dataLoad = defineTableLoad(({ form, page, sort, update }) =>
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
)
</script>

<template>
  <TableRender
    row-key="id"
    :form="searchForm"
    :columns="columns"
    :data-load="dataLoad"
    pageable
  />
</template>
```

### 3. 添加操作按钮

```typescript
const columns = defineColumns([
  { key: 'name', title: '姓名' },
  {
    key: 'actions',
    title: '操作',
    render: r => r.button([
      {
        content: '编辑',
        onClick: (record) => handleEdit(record)
      },
      {
        content: '删除',
        confirm: true,
        onClick: (record) => handleDelete(record)
      }
    ])
  }
])
```

### 4. 行选择

**单选：**
```vue
<script setup lang="ts">
const radioKey = ref<string>()
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    selection="radio"
    v-model:radio-key="radioKey"
  />
</template>
```

**多选：**
```vue
<script setup lang="ts">
const checkboxKeys = ref<string[]>([])
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    selection="checkbox"
    v-model:checkbox-keys="checkboxKeys"
  />
</template>
```

### 5. 导出数据

```vue
<!-- 方式1: 声明式 -->
<TableRender row-key="id" :columns="columns" :data-load="dataLoad" exportable />

<!-- 方式2: 编程式 -->
<script setup lang="ts">
const table = useTable('table')
function handleExport() {
  table.value.export({ filename: 'data.xlsx' })
}
</script>
```

### 6. 预览/编辑

```typescript
const table = useTable('table')

// 预览
function handlePreview(record: any) {
  table.value.preview({
    key: record.id,
    title: '用户详情',
    mode: 'drawer'
  })
}

// 编辑
async function handleEdit(record: any) {
  const result = await table.value.edit({
    key: record.id,
    form: editForm,
    title: '编辑用户',
    onSubmit: async (data) => {
      await updateUser(data)
      return true  // 返回 true 关闭对话框
    }
  })
}
```

## 项目特定用法

### 与 RequestPlugin 配合使用

table-render 的 `page` 和 `sort` 参数实现了 `@gopowerteam/request` 提供的 `RequestPlugin` 接口，可以直接传递给 Service 方法：

```typescript
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const dataLoad = defineTableLoad(({ form, page, sort, update }) => {
  // 直接将 page 和 sort 作为 RequestPlugin 传递
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => {
      update(content!)
    })
})
```

**关键点**:
- `page` 和 `sort` 参数实现了 `RequestPlugin` 接口
- Service 会自动调用 `before` 和 `after` 钩子处理分页和排序
- 使用 `filter(Boolean)` 过滤 undefined 值
- 可以与项目自定义的 RequestPlugin 组合使用

**项目自定义 RequestPlugin** (`src/bootstrap/extends/http/`):
- `PageService` - 处理分页
- `SortService` - 处理排序
- `LoadingService` - 处理加载状态
- `ParamsService` - 处理参数
- `TokenService` - 处理认证令牌

**对比通用方式**:

```typescript
// ❌ 通用方式（不推荐）
const dataLoad = defineTableLoad(async ({ form, page, update }) => {
  const response = await fetch('/api/data', {
    method: 'POST',
    body: JSON.stringify({
      ...form,
      pageIndex: page?.pageIndex,
      pageSize: page?.pageSize
    })
  })
  const { data, total } = await response.json()
  if (page) page.total = total  // 需要手动设置
  update(data)
})

// ✅ 项目推荐方式
const dataLoad = defineTableLoad(({ form, page, sort, update }) => {
  service.query(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
})
```

**完整示例**:

```vue
<script setup lang="ts">
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const columns = defineColumns([
  { key: 'name', title: '姓名', sortable: 'asc' },
  { key: 'jobNumber', title: '工号' }
])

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

**详细文档**：[与 RequestPlugin 配合使用](references/advanced.md#与-requestplugin-配合使用)

## 列渲染器

table-render 提供 12+ 开箱即用的列渲染器。

### 常用渲染器

| 渲染器 | 用途 | 示例 |
|--------|------|------|
| **text** | 文本显示 | `r => r.text()` |
| **dict** | 字典映射 | `r => r.dict({ dict: statusMap })` |
| **tag** | 标签显示 | `r => r.tag({ formatter: record => record.tags })` |
| **phone** | 电话号码 | `r => r.phone({ safe: true })` |
| **image** | 图片显示 | `r => r.image({ size: 50 })` |
| **currency** | 货币金额 | `r => r.currency({ prefix: '¥' })` |
| **date** | 日期时间 | `r => r.date({ format: 'datetime' })` |
| **progress** | 进度条 | `r => r.progress()` |
| **serial** | 序号 | `r => r.serial()` |
| **button** | 操作按钮 | `r => r.button([...])` |
| **dropdown** | 下拉菜单 | `r => r.dropdown({...})` |
| **render** | 自定义渲染 | `r => r.render((record) => <Custom />)` |

### 示例

```typescript
const columns = defineColumns([
  {
    key: 'serial',
    title: '序号',
    render: r => r.serial()
  },
  {
    key: 'name',
    title: '姓名',
    sortable: 'asc'
  },
  {
    key: 'status',
    title: '状态',
    render: r => r.dict({
      dict: new Map([['active', '启用'], ['inactive', '禁用']]),
      tag: 'success'
    })
  },
  {
    key: 'phone',
    title: '手机号',
    render: r => r.phone({ safe: true, allowCopy: true })
  },
  {
    key: 'amount',
    title: '金额',
    render: r => r.currency({ prefix: '¥', thousands: true })
  },
  {
    key: 'createdAt',
    title: '创建时间',
    render: r => r.date({ format: 'datetime' })
  }
])
```

**详细文档：** [列渲染器参考](references/renderers.md)

## 功能特性

### 分页

```vue
<!-- 服务端分页 -->
<TableRender pageable />

<!-- 客户端分页 -->
<TableRender pageable="client" />
```

### 排序

```typescript
// 单列排序
{ key: 'name', title: '姓名', sortable: 'asc' }

// 多列排序
<TableRender :sortable="{ name: 'asc', age: 'desc' }" />
```

### 筛选

```vue
<!-- 简单搜索 -->
<TableRender :columns="columns" />  <!-- 列配置 form: true -->

<!-- 复杂搜索 -->
<TableRender :form="searchForm" />
```

### 其他功能

- **拖拽排序：** `draggable`
- **导出：** `exportable`
- **列折叠：** `collapsable`
- **虚拟滚动：** `virtual-list`
- **自适应高度：** `auto-fill`

**详细文档：** [功能特性参考](references/features.md)

## 高级用法

### 表单集成

```vue
<script setup lang="ts">
import { defineForm } from '@gopowerteam/form-render'

const searchForm = defineForm([
  { key: 'name', title: '姓名', render: r => r.input() },
  { key: 'status', title: '状态', render: r => r.select({ options: statusMap }) }
])
</script>

<template>
  <TableRender
    :form="searchForm"
    :form-options="{ minWidth: 300, columns: 3 }"
  />
</template>
```

### 自定义渲染器

```tsx
{
  key: 'user',
  title: '用户信息',
  render: r => r.render((record) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
      <img src={record.avatar} style={{ width: 40, height: 40, borderRadius: '50%' }} />
      <div>
        <div style={{ fontWeight: 'bold' }}>{record.name}</div>
        <div style={{ fontSize: 12, color: '#999' }}>{record.email}</div>
      </div>
    </div>
  ))
}
```

### 性能优化

```vue
<!-- 虚拟滚动 -->
<TableRender virtual-list :height="600" />

<!-- 禁用列宽拖拽 -->
<TableRender :grabbable="false" />
```

**详细文档：** [高级用法参考](references/advanced.md)

## API 参考

### 核心 API

| API | 类型 | 用途 |
|-----|------|------|
| **TableRender** | 组件 | 表格渲染容器 |
| **defineColumns** | 函数 | 定义列配置 |
| **defineTableLoad** | 函数 | 定义数据加载 |
| **useTable** | Hook | 获取表格实例 |

### 表格方法

通过 `useTable` 获取实例：

```typescript
const table = useTable('table')

// 数据操作
table.value.reload()              // 重新加载
table.value.tableSource           // 当前数据
table.value.formSource            // 表单数据

// 预览/编辑
table.value.preview({ key: 1 })   // 预览
table.value.edit({ ... })         // 编辑

// 导出
table.value.export({ filename: 'data.xlsx' })
```

**详细文档：** [API 速查表](references/api-reference.md)

## 项目中的使用

项目已自动导入 TableRender 相关 API，无需手动 import：

```vue
<script setup lang="ts">
// 自动导入，无需 import
const columns = defineColumns([...])
const dataLoad = defineTableLoad(...)
const table = useTable('table')
</script>

<template>
  <TableRender row-key="id" :columns="columns" :data-load="dataLoad" />
</template>
```

## 决策指南

### 何时使用 table-render

✅ **适用场景：**
- 需要展示列表数据
- 需要分页、排序、筛选
- 需要行选择、导出
- 需要预览/编辑功能
- 需要多种列渲染器

❌ **不适用场景：**
- 简单的数据展示（使用 Arco Table 即可）
- 需要极度定制化的表格

### 渲染器选择

- **文本内容：** `text`
- **状态/类型：** `dict` + 标签
- **多个标签：** `tag`
- **电话号码：** `phone`（支持脱敏）
- **图片：** `image`（支持预览）
- **金额：** `currency`（支持单位转换）
- **日期：** `date`（支持多种格式）
- **进度：** `progress`
- **序号：** `serial`
- **操作按钮（< 3个）：** `button`
- **操作按钮（≥ 3个）：** `dropdown`
- **复杂内容：** `render`（自定义 JSX）

### 性能优化

| 数据量 | 推荐方案 |
|--------|---------|
| < 100 行 | 默认配置 |
| 100-1000 行 | 客户端分页 `pageable="client"` |
| > 1000 行 | 服务端分页 + 虚拟滚动 |

## 参考资料

- [API 速查表](references/api-reference.md) - Props、Methods、Events、Types
- [列渲染器](references/renderers.md) - 所有渲染器的详细用法
- [功能特性](references/features.md) - 分页、排序、筛选、选择、导出等
- [高级用法](references/advanced.md) - 表单集成、预览编辑、性能优化
