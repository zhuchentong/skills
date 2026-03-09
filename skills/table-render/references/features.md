# Table Render 功能特性

## 目录

- [分页 (Pagination)](#分页-pagination)
- [排序 (Sorting)](#排序-sorting)
- [筛选 (Filtering)](#筛选-filtering)
- [行选择 (Selection)](#行选择-selection)
- [拖拽排序 (Draggable)](#拖拽排序-draggable)
- [导出 (Export)](#导出-export)
- [列折叠 (Collapsable)](#列折叠-collapsable)
- [虚拟滚动 (Virtual List)](#虚拟滚动-virtual-list)
- [自适应高度](#自适应高度)

## 分页 (Pagination)

### 服务端分页

```vue
<script setup lang="ts">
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
  
  // 设置总数
  if (page) {
    page.total = total
  }
  
  update(data)
})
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

### 客户端分页

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  pageable="client"
/>
```

### 自定义分页配置

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  :pageable="{ index: 1, size: 20 }"
/>
```

### 分页位置

```vue
<!-- 顶部 -->
<TableRender page-position="top" />

<!-- 底部 -->
<TableRender page-position="bottom" />

<!-- 顶部和底部 -->
<TableRender page-position="all" />
```

### PageableOptions API

```typescript
interface PageableOptions {
  pageIndex: number      // 当前页码
  pageSize: number       // 每页条数
  pageSizeOpts: number[] // 每页条数选项
  pageLayouts: Array<...> // 分页布局
  total: number          // 总数
  reset: () => void      // 重置函数
}
```

## 排序 (Sorting)

### 单列排序

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名',
    sortable: 'asc' // 'asc' | 'desc'
  }
])
```

### 客户端排序

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名',
    sortable: 'asc'
  }
])
```

### 服务端排序

```typescript
const dataLoad = defineTableLoad(async ({ sort, update }) => {
  console.log('排序信息：', sort)
  
  const response = await fetch('/api/data', {
    method: 'POST',
    body: JSON.stringify({
      sortField: sort?.field,
      sortOrder: sort?.order
    })
  })
  
  const data = await response.json()
  update(data)
})
```

### 多列排序

```vue
<script setup lang="ts">
const sortable = {
  name: 'asc',
  age: 'desc'
}
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    :sortable="sortable"
  />
</template>
```

## 筛选 (Filtering)

### 简单搜索（每列一个输入框）

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名',
    form: true // 启用搜索
  },
  {
    key: 'email',
    title: '邮箱',
    form: true
  }
])
```

### 复杂搜索（自定义表单）

```vue
<script setup lang="ts">
import { defineForm } from '@gopowerteam/form-render'

const searchForm = defineForm([
  {
    key: 'name',
    title: '姓名',
    render: r => r.input({ placeholder: '请输入姓名' })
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
    key: 'dateRange',
    title: '日期范围',
    render: r => r.dateRange()
  }
])

const dataLoad = defineTableLoad(async ({ form, update }) => {
  console.log('搜索条件：', form)
  const data = await searchUsers(form)
  update(data)
})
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

### 表单布局配置

```vue
<TableRender
  :form="searchForm"
  :form-options="{
    minWidth: 300,
    columns: 3,
    labelAlign: 'left'
  }"
/>
```

## 行选择 (Selection)

### 单选

```vue
<script setup lang="ts">
const radioKey = ref<string>()
const radioRow = ref<Record<string, any>>()
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    selection="radio"
    v-model:radio-key="radioKey"
    v-model:radio-row="radioRow"
  />
</template>
```

### 多选

```vue
<script setup lang="ts">
const checkboxKeys = ref<string[]>([])
const checkboxRows = ref<Record<string, any>[]>([])
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    selection="checkbox"
    v-model:checkbox-keys="checkboxKeys"
    v-model:checkbox-rows="checkboxRows"
  />
</template>
```

### 条件选择

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  :selection="{
    type: 'checkbox',
    selectable: (record) => record.status === 'active'
  }"
/>
```

### 选择相关方法

```typescript
const table = useTable('table')

// 重置选择状态
table.value.resetSelection()

// 重新加载选择状态
table.value.reloadSelection()
```

## 拖拽排序 (Draggable)

### 基础用法

```vue
<script setup lang="ts">
const handleChange = (data, extra) => {
  if (extra.type === 'drag') {
    console.log('拖拽后的数据：', data)
    // 保存排序结果
    saveOrder(data)
  }
}
</script>

<template>
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    draggable
    @change="handleChange"
  />
</template>
```

## 导出 (Export)

### 声明式导出

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  exportable
/>
```

### 自定义文件名

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  :exportable="{ filename: '用户数据' }"
/>
```

### 编程式导出

```typescript
const table = useTable('table')

function handleExport() {
  table.value.export({
    filename: 'data.xlsx',
    columns: ['name', 'email'], // 只导出指定列
    source: customData // 导出自定义数据
  })
}
```

### 列导出配置

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名',
    exportable: true // 默认导出
  },
  {
    key: 'actions',
    title: '操作',
    exportable: false // 不导出
  },
  {
    key: 'amount',
    title: '金额',
    exportable: {
      formatter: (record) => `¥${record.amount}` // 自定义导出格式
    }
  }
])
```

## 列折叠 (Collapsable)

### 基础用法

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  collapsable
/>
```

### 默认折叠列

```typescript
const columns = defineColumns([
  {
    key: 'name',
    title: '姓名'
  },
  {
    key: 'description',
    title: '描述',
    collapsed: true // 默认折叠
  }
])
```

## 虚拟滚动 (Virtual List)

### 基础用法

```vue
<TableRender
  row-key="id"
  :columns="columns"
  :data-load="dataLoad"
  virtual-list
  :height="600"
/>
```

### 适用场景

- 数据量 > 1000 行
- 需要流畅滚动体验
- 内存敏感场景

## 自适应高度

### 基础用法

```vue
<div style="height: 100vh; display: flex; flex-direction: column;">
  <TableRender
    row-key="id"
    :columns="columns"
    :data-load="dataLoad"
    auto-fill
  />
</div>
```

### 注意事项

- 父容器必须有明确的高度
- 适用于 flex 布局场景
- 自动计算并填充可用空间
