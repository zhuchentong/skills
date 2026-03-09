# PageHeader 页头组件

PageHeader 组件用于展示页面标题和导航信息，常用于页面顶部。

## 目录

- [基础用法](#基础用法)
- [自定义内容](#自定义内容)
- [最佳实践](#最佳实践)

## 基础用法

### 简单页头

```vue
<template>
  <a-page-header title="页面标题" subtitle="副标题" />
</template>
```

### 带返回按钮

```vue
<template>
  <a-page-header
    title="详情页"
    subtitle="查看详情信息"
    :show-back="true"
    @back="handleBack"
  />
</template>

<script setup lang="ts">
const handleBack = () => {
  console.log('返回上一页')
}
</script>
```

### 隐藏返回按钮

```vue
<template>
  <a-page-header
    title="页面标题"
    :show-back="false"
  />
</template>
```

## 自定义内容

### 使用插槽

```vue
<template>
  <a-page-header title="页面标题" :show-back="true">
    <template #title>
      <a-space>
        <span>自定义标题</span>
        <a-tag color="arcoblue">新</a-tag>
      </a-space>
    </template>
    
    <template #subtitle>
      <a-space>
        <span>自定义副标题</span>
        <a-button type="text" size="small">查看更多</a-button>
      </a-space>
    </template>
    
    <template #extra>
      <a-space>
        <a-button type="primary">操作1</a-button>
        <a-button>操作2</a-button>
      </a-space>
    </template>
  </a-page-header>
</template>
```

### 带面包屑

```vue
<template>
  <div class="page-header-with-breadcrumb">
    <a-breadcrumb>
      <a-breadcrumb-item>首页</a-breadcrumb-item>
      <a-breadcrumb-item>列表页</a-breadcrumb-item>
      <a-breadcrumb-item>详情</a-breadcrumb-item>
    </a-breadcrumb>
    
    <a-page-header
      title="详情页"
      subtitle="查看详情信息"
      :show-back="true"
    />
  </div>
</template>
```

### 带内容区

```vue
<template>
  <a-page-header
    title="用户管理"
    subtitle="管理系统用户"
    :show-back="true"
  >
    <template #extra>
      <a-space>
        <a-button type="primary">
          <template #icon><i class="icon-park-outline:plus" /></template>
          新增用户
        </a-button>
      </a-space>
    </template>
    
    <template #content>
      <a-descriptions :column="3">
        <a-descriptions-item label="创建人">管理员</a-descriptions-item>
        <a-descriptions-item label="创建时间">2024-01-01</a-descriptions-item>
        <a-descriptions-item label="状态">
          <a-tag color="green">启用</a-tag>
        </a-descriptions-item>
      </a-descriptions>
    </template>
  </a-page-header>
</template>
```

## 最佳实践

### 1. 详情页页头

```vue
<template>
  <div class="detail-page">
    <a-page-header
      :title="detail.name"
      :subtitle="detail.description"
      :show-back="true"
      @back="handleBack"
    >
      <template #extra>
        <a-space>
          <a-button @click="handleEdit">
            <template #icon><i class="icon-park-outline:edit" /></template>
            编辑
          </a-button>
          <a-popconfirm content="确定删除吗？" @ok="handleDelete">
            <a-button status="danger">
              <template #icon><i class="icon-park-outline:delete" /></template>
              删除
            </a-button>
          </a-popconfirm>
        </a-space>
      </template>
      
      <template #content>
        <a-descriptions :column="4">
          <a-descriptions-item label="ID">{{ detail.id }}</a-descriptions-item>
          <a-descriptions-item label="状态">
            <a-tag :color="detail.status === 1 ? 'green' : 'red'">
              {{ detail.status === 1 ? '启用' : '禁用' }}
            </a-tag>
          </a-descriptions-item>
          <a-descriptions-item label="创建时间">{{ detail.createdAt }}</a-descriptions-item>
          <a-descriptions-item label="更新时间">{{ detail.updatedAt }}</a-descriptions-item>
        </a-descriptions>
      </template>
    </a-page-header>
    
    <a-divider />
    
    <div class="detail-content">
      <!-- 详细内容 -->
    </div>
  </div>
</template>

<script setup lang="ts">
const detail = reactive({
  id: '1001',
  name: '示例项目',
  description: '这是一个示例项目',
  status: 1,
  createdAt: '2024-01-01 10:00',
  updatedAt: '2024-01-02 15:30'
})

const handleBack = () => {
  // 返回上一页
}

const handleEdit = () => {
  // 编辑
}

const handleDelete = () => {
  // 删除
}
</script>
```

### 2. 表单页页头

```vue
<template>
  <div class="form-page">
    <a-page-header
      :title="isEdit ? '编辑用户' : '新增用户'"
      :show-back="true"
      @back="handleBack"
    >
      <template #extra>
        <a-space>
          <a-button @click="handleCancel">取消</a-button>
          <a-button type="primary" :loading="loading" @click="handleSubmit">
            保存
          </a-button>
        </a-space>
      </template>
    </a-page-header>
    
    <a-divider />
    
    <a-form :model="form" :rules="rules" layout="vertical">
      <!-- 表单内容 -->
    </a-form>
  </div>
</template>

<script setup lang="ts">
const props = defineProps<{
  id?: string
}>()

const isEdit = computed(() => !!props.id)
const loading = ref(false)
const form = reactive({ name: '', email: '' })
const rules = { name: [{ required: true }] }

const handleBack = () => {}
const handleCancel = () => {}
const handleSubmit = async () => {}
</script>
```

### 3. 列表页页头

```vue
<template>
  <div class="list-page">
    <a-page-header title="用户列表">
      <template #subtitle>
        <a-space>
          <span>共 {{ total }} 条记录</span>
        </a-space>
      </template>
      
      <template #extra>
        <a-space>
          <a-input-search
            v-model="keyword"
            placeholder="搜索用户"
            style="width: 200px"
          />
          <a-button type="primary" @click="handleAdd">
            <template #icon><i class="icon-park-outline:plus" /></template>
            新增
          </a-button>
        </a-space>
      </template>
    </a-page-header>
    
    <a-table :data="data" :pagination="pagination" />
  </div>
</template>

<script setup lang="ts">
const keyword = ref('')
const total = ref(100)
const data = ref([])
const pagination = reactive({ current: 1, pageSize: 10 })

const handleAdd = () => {}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 标题 | `string` | `-` |
| subtitle | 副标题 | `string` | `-` |
| show-back | 显示返回按钮 | `boolean` | `true` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| back | 点击返回按钮时触发 | `ev: Event` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| title | 标题 |
| subtitle | 副标题 |
| extra | 额外操作区 |
| content | 内容区 |

## 相关资源

- [官方文档](https://arco.design/vue/component/page-header)
