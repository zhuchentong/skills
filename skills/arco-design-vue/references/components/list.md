# List 列表

最基础的列表展示，可承载文字、列表、图片、段落。

## 何时使用

- 最基础的列表展示，可承载文字、列表、图片、段落，常用于后台数据展示页面。

## 代码示例

### 基础列表

基础列表。

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, title: '列表项 1', description: '这是列表项 1 的描述' },
  { id: 2, title: '列表项 2', description: '这是列表项 2 的描述' },
  { id: 3, title: '列表项 3', description: '这是列表项 3 的描述' },
])
</script>

<template>
  <a-list>
    <a-list-item v-for="item in data" :key="item.id">
      <a-list-item-meta :title="item.title" :description="item.description" />
    </a-list-item>
  </a-list>
</template>
```

### 带操作的列表

带操作按钮的列表。

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, title: '列表项 1' },
  { id: 2, title: '列表项 2' },
  { id: 3, title: '列表项 3' },
])

function handleEdit(item: any) {
  console.log('编辑:', item)
}

function handleDelete(item: any) {
  console.log('删除:', item)
}
</script>

<template>
  <a-list>
    <a-list-item v-for="item in data" :key="item.id">
      <a-list-item-meta :title="item.title" />
      <template #actions>
        <a-button type="text" size="small" @click="handleEdit(item)">编辑</a-button>
        <a-button type="text" size="small" status="danger" @click="handleDelete(item)">删除</a-button>
      </template>
    </a-list-item>
  </a-list>
</template>
```

### 带头像的列表

带头像的列表。

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, name: '张三', description: '前端工程师' },
  { id: 2, name: '李四', description: '后端工程师' },
  { id: 3, name: '王五', description: '产品经理' },
])
</script>

<template>
  <a-list>
    <a-list-item v-for="item in data" :key="item.id">
      <a-list-item-meta
        :title="item.name"
        :description="item.description"
      >
        <template #avatar>
          <a-avatar :style="{ backgroundColor: '#3370ff' }">{{ item.name[0] }}</a-avatar>
        </template>
      </a-list-item-meta>
    </a-list-item>
  </a-list>
</template>
```

### 竖排列表样式

竖排列表样式。

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, title: '标题 1', content: '内容 1' },
  { id: 2, title: '标题 2', content: '内容 2' },
  { id: 3, title: '标题 3', content: '内容 3' },
])
</script>

<template>
  <a-list :bordered="false">
    <a-list-item v-for="item in data" :key="item.id">
      <a-list-item-meta :title="item.title" :description="item.content" />
    </a-list-item>
  </a-list>
</template>
```

### 滚动加载

滚动加载。

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, title: '列表项 1' },
  { id: 2, title: '列表项 2' },
  { id: 3, title: '列表项 3' },
])

const loading = $ref(false)

async function handleReachBottom() {
  if (loading.value) return
  
  loading.value = true
  await new Promise(resolve => setTimeout(resolve, 1000))
  
  const newId = data.value.length + 1
  data.value.push({ id: newId, title: `列表项 ${newId}` })
  
  loading.value = false
}
</script>

<template>
  <a-list
    :bordered="true"
    @reach-bottom="handleReachBottom"
  >
    <a-list-item v-for="item in data" :key="item.id">
      <a-list-item-meta :title="item.title" />
    </a-list-item>
  </a-list>
</template>
```

### 栅格列表

栅格列表。

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, title: '项目 1' },
  { id: 2, title: '项目 2' },
  { id: 3, title: '项目 3' },
  { id: 4, title: '项目 4' },
])
</script>

<template>
  <a-list :grid-props="{ gutter: 20, span: 6 }">
    <a-list-item v-for="item in data" :key="item.id">
      <a-card>{{ item.title }}</a-card>
    </a-list-item>
  </a-list>
</template>
```

## API

### List Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| bordered | 是否显示边框 | `boolean` | `true` |
| size | 列表尺寸 | `'small' \| 'medium' \| 'large'` | `'medium'` |
| split | 是否显示分割线 | `boolean` | `true` |
| loading | 是否为加载状态 | `boolean` | `false` |
| hoverable | 是否显示悬浮效果 | `boolean` | `false` |
| grid-props | 栅格属性 | `object` | `-` |
| max-height | 列表最大高度 | `number` | `-` |
| scrollbar | 是否开启虚拟滚动条 | `boolean` | `false` |

### List Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| reach-bottom | 滚动到底部时触发 | - |

### List Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| header | 列表头部 | - |
| footer | 列表尾部 | - |
| empty | 空状态 | - |
| loading | 加载状态 | - |

### ListItem Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| action-layout | 操作栏布局方式 | `'horizontal' \| 'vertical'` | `'horizontal'` |

### ListItem Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| actions | 操作栏 | - |
| extra | 额外内容 | - |
| meta | 元信息 | - |

### ListItemMeta Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 标题 | `string` | `-` |
| description | 描述 | `string` | `-` |

### ListItemMeta Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| avatar | 头像 | - |
| title | 标题 | - |
| description | 描述 | - |

## 最佳实践

### 1. 文章列表

```vue
<script setup lang="ts">
const articles = $ref([
  {
    id: 1,
    title: '文章标题 1',
    description: '这是文章的描述内容',
    author: '张三',
    date: '2023-01-01',
  },
  {
    id: 2,
    title: '文章标题 2',
    description: '这是文章的描述内容',
    author: '李四',
    date: '2023-01-02',
  },
])
</script>

<template>
  <a-list>
    <a-list-item v-for="article in articles" :key="article.id">
      <a-list-item-meta
        :title="article.title"
        :description="article.description"
      >
        <template #avatar>
          <a-avatar :style="{ backgroundColor: '#3370ff' }">
            {{ article.author[0] }}
          </a-avatar>
        </template>
      </a-list-item-meta>
      <template #extra>
        <span class="text-gray-500">{{ article.date }}</span>
      </template>
    </a-list-item>
  </a-list>
</template>
```

### 2. 用户列表

```vue
<script setup lang="ts">
const users = $ref([
  { id: 1, name: '张三', email: 'zhangsan@example.com', status: 'active' },
  { id: 2, name: '李四', email: 'lisi@example.com', status: 'inactive' },
])

function handleEdit(user: any) {
  console.log('编辑:', user)
}

function handleDelete(user: any) {
  console.log('删除:', user)
}
</script>

<template>
  <a-list>
    <a-list-item v-for="user in users" :key="user.id">
      <a-list-item-meta
        :title="user.name"
        :description="user.email"
      >
        <template #avatar>
          <a-avatar :style="{ backgroundColor: '#3370ff' }">
            {{ user.name[0] }}
          </a-avatar>
        </template>
      </a-list-item-meta>
      <template #extra>
        <a-space>
          <a-tag :color="user.status === 'active' ? 'green' : 'red'">
            {{ user.status === 'active' ? '启用' : '禁用' }}
          </a-tag>
          <a-button type="text" size="small" @click="handleEdit(user)">编辑</a-button>
          <a-button type="text" size="small" status="danger" @click="handleDelete(user)">删除</a-button>
        </a-space>
      </template>
    </a-list-item>
  </a-list>
</template>
```

### 3. 通知列表

```vue
<script setup lang="ts">
const notifications = $ref([
  { id: 1, title: '系统通知', content: '系统将于今晚维护', time: '10分钟前', read: false },
  { id: 2, title: '消息通知', content: '您有一条新消息', time: '1小时前', read: true },
])
</script>

<template>
  <a-list>
    <a-list-item v-for="item in notifications" :key="item.id">
      <a-list-item-meta :title="item.title" :description="item.content" />
      <template #extra>
        <a-space direction="vertical" align="end">
          <span class="text-sm text-gray-500">{{ item.time }}</span>
          <a-badge v-if="!item.read" dot />
        </a-space>
      </template>
    </a-list-item>
  </a-list>
</template>
```

## 常见问题

### 1. 如何添加列表头部和尾部？

```vue
<template>
  <a-list>
    <template #header>
      <div>列表头部</div>
    </template>
    
    <a-list-item>列表项</a-list-item>
    
    <template #footer>
      <div>列表尾部</div>
    </template>
  </a-list>
</template>
```

### 2. 如何自定义空状态？

```vue
<script setup lang="ts">
const data = $ref([])
</script>

<template>
  <a-list>
    <template #empty>
      <a-empty description="暂无数据">
        <a-button type="primary">添加</a-button>
      </a-empty>
    </template>
    
    <a-list-item v-for="item in data" :key="item.id">
      {{ item.title }}
    </a-list-item>
  </a-list>
</template>
```

### 3. 如何实现虚拟滚动？

```vue
<script setup lang="ts">
const data = $ref(Array.from({ length: 1000 }, (_, i) => ({
  id: i + 1,
  title: `列表项 ${i + 1}`,
})))
</script>

<template>
  <a-list
    :max-height="400"
    :scrollbar="true"
    virtual-list-props
  >
    <a-list-item v-for="item in data" :key="item.id">
      {{ item.title }}
    </a-list-item>
  </a-list>
</template>
```

## 与其他组件的配合

### 配合分页使用

```vue
<script setup lang="ts">
const current = $ref(1)
const pageSize = 10
const total = 100

const data = computed(() => {
  const start = (current.value - 1) * pageSize
  return Array.from({ length: pageSize }, (_, i) => ({
    id: start + i + 1,
    title: `列表项 ${start + i + 1}`,
  }))
})
</script>

<template>
  <div>
    <a-list>
      <a-list-item v-for="item in data" :key="item.id">
        {{ item.title }}
      </a-list-item>
    </a-list>
    
    <a-pagination
      v-model:current="current"
      :total="total"
      :page-size="pageSize"
      class="mt-4"
    />
  </div>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, title: '项目 1', description: '描述 1' },
  { id: 2, title: '项目 2', description: '描述 2' },
])
</script>

<template>
  <a-list :grid-props="{ gutter: 16, span: 8 }">
    <a-list-item v-for="item in data" :key="item.id">
      <a-card :title="item.title">
        {{ item.description }}
      </a-card>
    </a-list-item>
  </a-list>
</template>
```
