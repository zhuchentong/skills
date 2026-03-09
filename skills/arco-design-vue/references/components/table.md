# Table 表格组件

Table 是最常用的数据展示组件，用于展示结构化数据。

## 目录

- [基础用法](#基础用法)
- [核心属性](#核心属性)
- [列配置](#列配置)
- [分页](#分页)
- [排序和筛选](#排序和筛选)
- [选择功能](#选择功能)
- [自定义渲染](#自定义渲染)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单表格

```vue
<template>
  <a-table :data="tableData" :columns="columns" />
</template>

<script setup lang="ts">
interface TableData {
  id: number
  name: string
  email: string
  age: number
}

const tableData = ref<TableData[]>([
  { id: 1, name: '张三', email: 'zhangsan@example.com', age: 25 },
  { id: 2, name: '李四', email: 'lisi@example.com', age: 30 },
  { id: 3, name: '王五', email: 'wangwu@example.com', age: 28 }
])

const columns = [
  { title: 'ID', dataIndex: 'id' },
  { title: '姓名', dataIndex: 'name' },
  { title: '邮箱', dataIndex: 'email' },
  { title: '年龄', dataIndex: 'age' }
]
</script>
```

### 带分页的表格

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    :pagination="pagination"
    :loading="loading"
    @page-change="handlePageChange"
  />
</template>

<script setup lang="ts">
const loading = ref(false)
const tableData = ref([])

const columns = [
  { title: 'ID', dataIndex: 'id' },
  { title: '姓名', dataIndex: 'name' }
]

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const loadData = async () => {
  loading.value = true
  try {
    const res = await api.getData({
      page: pagination.current,
      pageSize: pagination.pageSize
    })
    tableData.value = res.data.list
    pagination.total = res.data.total
  } finally {
    loading.value = false
  }
}

const handlePageChange = (page: number) => {
  pagination.current = page
  loadData()
}

onMounted(() => {
  loadData()
})
</script>
```

## 核心属性

### 基础属性

```typescript
interface TableProps {
  data: any[]                    // 表格数据
  columns: TableColumnData[]     // 列配置
  rowKey: string | ((record) => string)  // 行键
  loading: boolean               // 加载状态
  bordered: boolean | { wrapper?: boolean, cell?: boolean }  // 边框
  stripe: boolean                // 斑马纹
  hoverable: boolean             // 悬停效果
  showHeader: boolean            // 显示表头
  size: 'mini' | 'small' | 'medium' | 'large'  // 表格大小
}
```

### 分页属性

```typescript
interface Pagination {
  current: number        // 当前页
  pageSize: number       // 每页条数
  total: number          // 总条数
  showTotal: boolean     // 显示总数
  showJumper: boolean    // 显示跳转
  showPageSize: boolean  // 显示每页条数切换
  pageSizeOptions: number[]  // 每页条数选项
  simple: boolean        // 简单分页
}
```

## 列配置

### 基础列配置

```typescript
interface TableColumnData {
  title: string              // 列标题
  dataIndex: string          // 数据字段名
  width: number              // 列宽度
  align: 'left' | 'center' | 'right'  // 对齐方式
  fixed: 'left' | 'right'    // 固定列
  ellipsis: boolean          // 文本溢出省略
  tooltip: boolean           // 溢出显示 tooltip
}
```

### 完整示例

```vue
<script setup lang="ts">
import type { TableColumnData } from '@arco-design/web-vue'

const columns: TableColumnData[] = [
  {
    title: 'ID',
    dataIndex: 'id',
    width: 100,
    align: 'center',
    fixed: 'left'
  },
  {
    title: '姓名',
    dataIndex: 'name',
    width: 150,
    ellipsis: true,
    tooltip: true
  },
  {
    title: '邮箱',
    dataIndex: 'email',
    width: 200,
    ellipsis: true,
    tooltip: true
  },
  {
    title: '年龄',
    dataIndex: 'age',
    width: 100,
    align: 'center',
    sorter: (a, b) => a.age - b.age  // 排序
  },
  {
    title: '状态',
    dataIndex: 'status',
    width: 120,
    render: ({ record }) => {
      return h(ATag, { color: record.status === 1 ? 'green' : 'red' }, 
        () => record.status === 1 ? '启用' : '禁用'
      )
    }
  },
  {
    title: '操作',
    slotName: 'action',
    width: 150,
    fixed: 'right'
  }
]
</script>

<template>
  <a-table :data="tableData" :columns="columns">
    <template #action="{ record }">
      <a-button type="text" size="small" @click="handleEdit(record)">编辑</a-button>
      <a-button type="text" size="small" status="danger" @click="handleDelete(record)">
        删除
      </a-button>
    </template>
  </a-table>
</template>
```

## 分页

### 前端分页

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    :pagination="{
      current: current,
      pageSize: pageSize,
      total: tableData.length
    }"
    @page-change="handlePageChange"
    @page-size-change="handlePageSizeChange"
  />
</template>

<script setup lang="ts">
const current = ref(1)
const pageSize = ref(10)

const handlePageChange = (page: number) => {
  current.value = page
}

const handlePageSizeChange = (size: number) => {
  pageSize.value = size
  current.value = 1  // 重置到第一页
}
</script>
```

### 后端分页

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    :pagination="pagination"
    :loading="loading"
    @page-change="handlePageChange"
    @page-size-change="handlePageSizeChange"
  />
</template>

<script setup lang="ts">
const loading = ref(false)
const tableData = ref([])

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0,
  showTotal: true,
  showJumper: true,
  showPageSize: true,
  pageSizeOptions: [10, 20, 50, 100]
})

const loadData = async () => {
  loading.value = true
  try {
    const res = await api.getData({
      page: pagination.current,
      pageSize: pagination.pageSize
    })
    tableData.value = res.data.list
    pagination.total = res.data.total
  } finally {
    loading.value = false
  }
}

const handlePageChange = (page: number) => {
  pagination.current = page
  loadData()
}

const handlePageSizeChange = (size: number) => {
  pagination.pageSize = size
  pagination.current = 1
  loadData()
}
</script>
```

## 排序和筛选

### 排序

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    @sorter-change="handleSorterChange"
  />
</template>

<script setup lang="ts">
const columns = [
  {
    title: '年龄',
    dataIndex: 'age',
    sorter: (a, b) => a.age - b.age,  // 前端排序
    defaultSortOrder: 'ascend'  // 默认升序
  },
  {
    title: '创建时间',
    dataIndex: 'createdAt',
    sorter: true  // 后端排序
  }
]

const handleSorterChange = (dataIndex: string, direction: string) => {
  if (direction) {
    // 后端排序
    loadData({ sortField: dataIndex, sortOrder: direction })
  }
}
</script>
```

### 筛选

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    @filter-change="handleFilterChange"
  />
</template>

<script setup lang="ts">
const columns = [
  {
    title: '状态',
    dataIndex: 'status',
    filterable: {
      filters: [
        { text: '启用', value: 1 },
        { text: '禁用', value: 0 }
      ],
      filter: (value, record) => record.status === value
    }
  }
]

const handleFilterChange = (dataIndex: string, filteredValues: string[]) => {
  console.log(dataIndex, filteredValues)
  // 重新加载数据
}
</script>
```

## 选择功能

### 单选

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    :row-selection="rowSelection"
  />
</template>

<script setup lang="ts">
const selectedRowKeys = ref([])
const selectedRow = ref(null)

const rowSelection = reactive({
  type: 'radio',
  selectedRowKeys,
  onChange: (keys, key, record) => {
    selectedRowKeys.value = keys
    selectedRow.value = record
  }
})
</script>
```

### 多选

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    :row-selection="rowSelection"
  />
</template>

<script setup lang="ts">
const selectedRowKeys = ref([])
const selectedRows = ref([])

const rowSelection = reactive({
  type: 'checkbox',
  selectedRowKeys,
  onChange: (keys, rows) => {
    selectedRowKeys.value = keys
    selectedRows.value = rows
  },
  checkboxProps: (record) => {
    return {
      disabled: record.disabled  // 禁用某些行
    }
  }
})
</script>
```

## 自定义渲染

### 使用插槽

```vue
<template>
  <a-table :data="tableData" :columns="columns">
    <!-- 自定义头像列 -->
    <template #avatar="{ record }">
      <a-avatar :image-url="record.avatar" />
    </template>
    
    <!-- 自定义状态列 -->
    <template #status="{ record }">
      <a-tag :color="record.status === 1 ? 'green' : 'red'">
        {{ record.status === 1 ? '启用' : '禁用' }}
      </a-tag>
    </template>
    
    <!-- 自定义操作列 -->
    <template #action="{ record }">
      <a-space>
        <a-button type="text" size="small" @click="handleEdit(record)">
          编辑
        </a-button>
        <a-button type="text" size="small" status="danger" @click="handleDelete(record)">
          删除
        </a-button>
      </a-space>
    </template>
  </a-table>
</template>

<script setup lang="ts">
const columns = [
  { title: '头像', slotName: 'avatar', width: 80 },
  { title: '姓名', dataIndex: 'name' },
  { title: '状态', slotName: 'status', width: 100 },
  { title: '操作', slotName: 'action', width: 150 }
]
</script>
```

### 使用 render 函数

```vue
<script setup lang="ts">
import { h } from 'vue'
import { Tag, Button } from '@arco-design/web-vue'

const columns = [
  {
    title: '状态',
    dataIndex: 'status',
    render: ({ record }) => {
      return h(Tag, {
        color: record.status === 1 ? 'green' : 'red'
      }, () => record.status === 1 ? '启用' : '禁用')
    }
  },
  {
    title: '操作',
    render: ({ record }) => {
      return h('div', [
        h(Button, {
          type: 'text',
          size: 'small',
          onClick: () => handleEdit(record)
        }, () => '编辑'),
        h(Button, {
          type: 'text',
          size: 'small',
          status: 'danger',
          onClick: () => handleDelete(record)
        }, () => '删除')
      ])
    }
  }
]
</script>
```

## 最佳实践

### 1. 设置 row-key

```vue
<!-- ✅ 推荐：始终设置 row-key -->
<a-table :data="tableData" :row-key="(record) => record.id" />

<!-- ❌ 避免：不设置 row-key 可能导致问题 -->
<a-table :data="tableData" />
```

### 2. 处理加载状态

```vue
<template>
  <a-table :data="tableData" :loading="loading" />
</template>

<script setup lang="ts">
const loading = ref(false)

const loadData = async () => {
  loading.value = true
  try {
    // 加载数据
  } finally {
    loading.value = false  // 确保 loading 被重置
  }
}
</script>
```

### 3. 使用 TypeScript 类型

```vue
<script setup lang="ts">
import type { TableColumnData, TableInstance } from '@arco-design/web-vue'

interface UserData {
  id: number
  name: string
  email: string
}

const tableData = ref<UserData[]>([])
const tableRef = ref<TableInstance>()

const columns: TableColumnData[] = [
  { title: 'ID', dataIndex: 'id' },
  { title: '姓名', dataIndex: 'name' },
  { title: '邮箱', dataIndex: 'email' }
]
</script>
```

### 4. 性能优化

```vue
<template>
  <!-- 大数据量使用虚拟滚动 -->
  <a-table
    :data="largeData"
    :virtual-list-props="{ height: 400 }"
  />
  
  <!-- 或者使用分页 -->
  <a-table
    :data="tableData"
    :pagination="pagination"
    @page-change="handlePageChange"
  />
</template>
```

### 5. 响应式列宽

```vue
<script setup lang="ts">
const columns = computed(() => {
  const baseColumns = [
    { title: 'ID', dataIndex: 'id', width: 100 },
    { title: '姓名', dataIndex: 'name' }
  ]
  
  // 根据屏幕宽度调整
  if (window.innerWidth > 1200) {
    baseColumns.push({ title: '详细描述', dataIndex: 'description' })
  }
  
  return baseColumns
})
</script>
```

## 常见问题

### 1. 分页不工作

**问题**: 点击分页器但数据没有变化

**解决**: 必须处理 `page-change` 事件

```vue
<template>
  <a-table
    :data="tableData"
    :pagination="pagination"
    @page-change="handlePageChange"
  />
</template>
```

### 2. 选择状态丢失

**问题**: 分页后之前选择的数据丢失

**解决**: 保存选中的数据

```vue
<script setup lang="ts">
const allSelectedRows = ref([])

const rowSelection = reactive({
  type: 'checkbox',
  selectedRowKeys: [],
  onChange: (keys, rows) => {
    // 保存所有选中的数据
    allSelectedRows.value = rows
  }
})
</script>
```

### 3. 固定列不生效

**问题**: 设置了 fixed 但列没有固定

**解决**: 需要同时设置 width

```vue
<script setup lang="ts">
const columns = [
  {
    title: '操作',
    slotName: 'action',
    width: 150,  // 必须设置宽度
    fixed: 'right'
  }
]
</script>
```

### 4. 数据不更新

**问题**: 修改数据后表格没有更新

**解决**: 确保正确使用响应式

```vue
<script setup lang="ts">
// ❌ 错误
const tableData = []

// ✅ 正确
const tableData = ref([])

const loadData = async () => {
  const res = await api.getData()
  tableData.value = res.data  // 正确更新
}
</script>
```

## 完整示例

```vue
<template>
  <div class="table-container">
    <!-- 搜索栏 -->
    <div class="search-bar">
      <a-input v-model="searchForm.keyword" placeholder="搜索姓名" />
      <a-button type="primary" @click="handleSearch">搜索</a-button>
    </div>
    
    <!-- 表格 -->
    <a-table
      :data="tableData"
      :columns="columns"
      :pagination="pagination"
      :loading="loading"
      :row-key="(record) => record.id"
      :stripe="true"
      :bordered="{ wrapper: true, cell: true }"
      @page-change="handlePageChange"
      @page-size-change="handlePageSizeChange"
    >
      <template #status="{ record }">
        <a-tag :color="record.status === 1 ? 'green' : 'red'">
          {{ record.status === 1 ? '启用' : '禁用' }}
        </a-tag>
      </template>
      
      <template #action="{ record }">
        <a-space>
          <a-button type="text" size="small" @click="handleEdit(record)">
            编辑
          </a-button>
          <a-popconfirm
            content="确定要删除吗？"
            @ok="handleDelete(record)"
          >
            <a-button type="text" size="small" status="danger">
              删除
            </a-button>
          </a-popconfirm>
        </a-space>
      </template>
    </a-table>
  </div>
</template>

<script setup lang="ts">
import type { TableColumnData } from '@arco-design/web-vue'

interface UserData {
  id: number
  name: string
  email: string
  status: number
}

const loading = ref(false)
const tableData = ref<UserData[]>([])
const searchForm = reactive({
  keyword: ''
})

const columns: TableColumnData[] = [
  { title: 'ID', dataIndex: 'id', width: 100 },
  { title: '姓名', dataIndex: 'name', width: 150 },
  { title: '邮箱', dataIndex: 'email', width: 200 },
  { title: '状态', slotName: 'status', width: 100 },
  { title: '操作', slotName: 'action', width: 150, fixed: 'right' }
]

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0,
  showTotal: true,
  showJumper: true,
  showPageSize: true,
  pageSizeOptions: [10, 20, 50, 100]
})

const loadData = async () => {
  loading.value = true
  try {
    const res = await api.getUserList({
      page: pagination.current,
      pageSize: pagination.pageSize,
      keyword: searchForm.keyword
    })
    tableData.value = res.data.list
    pagination.total = res.data.total
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  pagination.current = 1
  loadData()
}

const handlePageChange = (page: number) => {
  pagination.current = page
  loadData()
}

const handlePageSizeChange = (size: number) => {
  pagination.pageSize = size
  pagination.current = 1
  loadData()
}

const handleEdit = (record: UserData) => {
  console.log('编辑', record)
}

const handleDelete = async (record: UserData) => {
  try {
    await api.deleteUser(record.id)
    Message.success('删除成功')
    loadData()
  } catch (error) {
    Message.error('删除失败')
  }
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.table-container {
  padding: 20px;
}

.search-bar {
  margin-bottom: 16px;
  display: flex;
  gap: 12px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/table)
- [Table API](https://arco.design/vue/component/table#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/table/interface.d.ts)
