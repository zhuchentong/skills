# Pagination 分页组件

Pagination 是常用的分页组件，用于数据分页展示。

## 目录

- [基础用法](#基础用法)
- [分页配置](#分页配置)
- [分页样式](#分页样式)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单分页

```vue
<template>
  <a-pagination 
    :total="100"
    :current="current"
    @change="handlePageChange"
  />
</template>

<script setup lang="ts">
const current = ref(1)

const handlePageChange = (page: number) => {
  current.value = page
  console.log('当前页:', page)
}
</script>
```

### 带页码大小选择

```vue
<template>
  <a-pagination 
    :total="100"
    :current="current"
    :page-size="pageSize"
    show-page-size
    @change="handlePageChange"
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
  current.value = 1
}
</script>
```

### 带总数显示

```vue
<template>
  <a-pagination 
    :total="100"
    :current="current"
    show-total
  />
</template>
```

### 带跳转

```vue
<template>
  <a-pagination 
    :total="100"
    :current="current"
    show-jumper
  />
</template>
```

## 分页配置

### 基础配置

```vue
<template>
  <a-pagination 
    :total="total"
    :current="current"
    :page-size="pageSize"
    :page-size-options="[10, 20, 50, 100]"
    show-total
    show-page-size
    show-jumper
    @change="handlePageChange"
    @page-size-change="handlePageSizeChange"
  />
</template>

<script setup lang="ts">
const total = ref(1000)
const current = ref(1)
const pageSize = ref(20)

const handlePageChange = (page: number) => {
  current.value = page
  // 加载数据
  loadData()
}

const handlePageSizeChange = (size: number) => {
  pageSize.value = size
  current.value = 1
  // 加载数据
  loadData()
}

const loadData = async () => {
  const data = await fetchData({
    page: current.value,
    pageSize: pageSize.value
  })
  // 处理数据
}
</script>
```

### 简单模式

```vue
<template>
  <a-pagination 
    :total="100"
    :current="current"
    simple
  />
</template>
```

### 隐藏单页

```vue
<template>
  <a-pagination 
    :total="10"
    hide-on-single-page
  />
</template>
```

### 显示更多

```vue
<template>
  <a-pagination 
    :total="1000"
    :current="current"
    show-more
  />
</template>
```

## 分页样式

### 不同尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-pagination :total="100" size="mini" />
    <a-pagination :total="100" size="small" />
    <a-pagination :total="100" size="medium" />
    <a-pagination :total="100" size="large" />
  </a-space>
</template>
```

### 简单模式

```vue
<template>
  <a-space direction="vertical">
    <a-pagination :total="100" simple />
    <a-pagination :total="100" simple size="small" />
    <a-pagination :total="100" simple size="large" />
  </a-space>
</template>
```

### 自定义样式

```vue
<template>
  <a-pagination 
    :total="100"
    :page-item-style="{ backgroundColor: '#f0f0f0' }"
    :active-page-item-style="{ backgroundColor: '#165dff' }"
  />
</template>
```

## 最佳实践

### 1. 与表格结合

```vue
<template>
  <div>
    <a-table 
      :data="tableData"
      :loading="loading"
      :pagination="false"
    />
    <a-pagination 
      :total="total"
      :current="current"
      :page-size="pageSize"
      show-total
      show-jumper
      show-page-size
      style="margin-top: 16px; text-align: right"
      @change="handlePageChange"
      @page-size-change="handlePageSizeChange"
    />
  </div>
</template>

<script setup lang="ts">
const tableData = ref([])
const loading = ref(false)
const total = ref(0)
const current = ref(1)
const pageSize = ref(10)

const loadData = async () => {
  loading.value = true
  try {
    const { data, total: totalCount } = await fetchData({
      page: current.value,
      pageSize: pageSize.value
    })
    tableData.value = data
    total.value = totalCount
  } finally {
    loading.value = false
  }
}

const handlePageChange = (page: number) => {
  current.value = page
  loadData()
}

const handlePageSizeChange = (size: number) => {
  pageSize.value = size
  current.value = 1
  loadData()
}

onMounted(() => {
  loadData()
})
</script>
```

### 2. 与列表结合

```vue
<template>
  <div>
    <a-list :data="listData">
      <template #item="{ item }">
        <a-list-item>{{ item.title }}</a-list-item>
      </template>
    </a-list>
    <a-pagination 
      :total="total"
      :current="current"
      show-total
      style="margin-top: 16px"
      @change="handlePageChange"
    />
  </div>
</template>

<script setup lang="ts">
const listData = ref([])
const total = ref(0)
const current = ref(1)

const handlePageChange = (page: number) => {
  current.value = page
  loadData()
}

const loadData = async () => {
  const { data, total: totalCount } = await fetchData({
    page: current.value
  })
  listData.value = data
  total.value = totalCount
}
</script>
```

### 3. 页码变化回调

```vue
<template>
  <a-pagination 
    :total="total"
    :current="current"
    @change="handleChange"
  />
</template>

<script setup lang="ts">
const handleChange = (page: number) => {
  console.log('页码变化:', page)
  current.value = page
}
</script>
```

### 4. 页码大小变化回调

```vue
<template>
  <a-pagination 
    :total="total"
    :current="current"
    :page-size="pageSize"
    show-page-size
    @page-size-change="handlePageSizeChange"
  />
</template>

<script setup lang="ts">
const handlePageSizeChange = (size: number) => {
  console.log('页码大小变化:', size)
  pageSize.value = size
  current.value = 1
}
</script>
```

### 5. 禁用状态

```vue
<template>
  <a-pagination 
    :total="100"
    disabled
  />
</template>
```

### 6. 缓冲区大小

```vue
<template>
  <a-pagination 
    :total="1000"
    :buffer-size="2"
  />
</template>
```

## 常见问题

### 1. 页码不更新

**问题**: 点击分页后页码不更新

**解决**: 使用 v-model 或 @change 事件

```vue
<script setup lang="ts">
// ❌ 错误：没有监听变化
const current = ref(1)
</script>

<template>
  <!-- ✅ 正确：使用 v-model -->
  <a-pagination v-model:current="current" :total="100" />
  
  <!-- ✅ 正确：使用 @change -->
  <a-pagination 
    :current="current"
    :total="100"
    @change="(page) => current = page"
  />
</template>
```

### 2. 页码大小变化不生效

**问题**: 改变页码大小后数据不更新

**解决**: 监听 page-size-change 事件

```vue
<template>
  <a-pagination 
    :total="100"
    :page-size="pageSize"
    show-page-size
    @page-size-change="handlePageSizeChange"
  />
</template>

<script setup lang="ts">
const handlePageSizeChange = (size: number) => {
  pageSize.value = size
  current.value = 1  // 重置到第一页
  loadData()         // 重新加载数据
}
</script>
```

### 3. 总数不正确

**问题**: 分页总数显示不正确

**解决**: 从后端获取总数

```vue
<script setup lang="ts">
const loadData = async () => {
  const { data, total } = await fetchData()
  tableData.value = data
  totalCount.value = total  // 使用后端返回的总数
}
</script>
```

### 4. 单页时显示分页

**问题**: 数据只有一页时仍然显示分页

**解决**: 使用 hide-on-single-page

```vue
<template>
  <a-pagination 
    :total="10"
    hide-on-single-page
  />
</template>
```

### 5. 分页位置问题

**问题**: 分页位置不对齐

**解决**: 使用样式调整

```vue
<template>
  <a-pagination 
    :total="100"
    style="text-align: right; margin-top: 16px"
  />
</template>
```

## 完整示例

```vue
<template>
  <div class="pagination-demo">
    <!-- 搜索条件 -->
    <a-card title="搜索条件" style="margin-bottom: 16px">
      <a-form :model="searchForm" layout="inline">
        <a-form-item label="关键词">
          <a-input 
            v-model="searchForm.keyword"
            placeholder="请输入关键词"
            allow-clear
          />
        </a-form-item>
        <a-form-item label="状态">
          <a-select 
            v-model="searchForm.status"
            placeholder="请选择状态"
            allow-clear
            style="width: 150px"
          >
            <a-option value="active">启用</a-option>
            <a-option value="inactive">禁用</a-option>
          </a-select>
        </a-form-item>
        <a-form-item>
          <a-space>
            <a-button type="primary" @click="handleSearch">搜索</a-button>
            <a-button @click="handleReset">重置</a-button>
          </a-space>
        </a-form-item>
      </a-form>
    </a-card>
    
    <!-- 数据表格 -->
    <a-card title="数据列表">
      <a-table 
        :data="tableData"
        :loading="loading"
        :pagination="false"
        :columns="columns"
      />
      
      <!-- 分页 -->
      <a-pagination 
        :total="total"
        :current="current"
        :page-size="pageSize"
        :page-size-options="[10, 20, 50, 100]"
        show-total
        show-jumper
        show-page-size
        style="margin-top: 16px; text-align: right"
        @change="handlePageChange"
        @page-size-change="handlePageSizeChange"
      />
    </a-card>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const searchForm = reactive({
  keyword: '',
  status: ''
})

const tableData = ref([])
const loading = ref(false)
const total = ref(0)
const current = ref(1)
const pageSize = ref(10)

const columns = [
  { title: 'ID', dataIndex: 'id' },
  { title: '名称', dataIndex: 'name' },
  { title: '状态', dataIndex: 'status' },
  { title: '创建时间', dataIndex: 'createdAt' }
]

const loadData = async () => {
  loading.value = true
  try {
    const { data, total: totalCount } = await fetchData({
      page: current.value,
      pageSize: pageSize.value,
      ...searchForm
    })
    tableData.value = data
    total.value = totalCount
  } catch (error) {
    Message.error('加载数据失败')
  } finally {
    loading.value = false
  }
}

const handlePageChange = (page: number) => {
  current.value = page
  loadData()
}

const handlePageSizeChange = (size: number) => {
  pageSize.value = size
  current.value = 1
  loadData()
}

const handleSearch = () => {
  current.value = 1
  loadData()
}

const handleReset = () => {
  searchForm.keyword = ''
  searchForm.status = ''
  current.value = 1
  loadData()
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.pagination-demo {
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/pagination)
- [Pagination API](https://arco.design/vue/component/pagination#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/pagination/interface.d.ts)
