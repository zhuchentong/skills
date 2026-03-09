# Skeleton 骨架屏

在需要等待加载内容的位置提供一个占位图形组合。

## 何时使用

- 网络较慢，需要长时间等待加载过程的情况下。
- 图文信息内容较多且格式一致。
- 被 `include` 包括的页面中。

## 代码示例

### 基础用法

最简单的占位效果。

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-line :rows="3" />
  </a-skeleton>
</template>
```

### 段落

显示段落占位图。

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-line :rows="4" :widths="['60%', '80%', '40%', '90%']" />
  </a-skeleton>
</template>
```

### 头像和标题

包含头像和标题的骨架屏。

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-shape shape="circle" />
    <a-space direction="vertical" :size="4" fill>
      <a-skeleton-line :widths="['30%']" />
      <a-skeleton-line :widths="['50%']" />
    </a-space>
  </a-skeleton>
</template>
```

### 组合

组合显示。

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-line :widths="['40%']" />
    <a-skeleton-line :rows="3" />
    <a-skeleton-shape />
  </a-skeleton>
</template>
```

### 动画

关闭动画效果。

```vue
<template>
  <a-skeleton :animation="false">
    <a-skeleton-line :rows="3" />
  </a-skeleton>
</template>
```

### 列表项

列表项骨架屏。

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-line v-for="i in 5" :key="i" :widths="['100%']" />
  </a-skeleton>
</template>
```

### 卡片

卡片骨架屏。

```vue
<template>
  <a-card>
    <a-skeleton :animation="true">
      <a-skeleton-shape style="width: 100%; height: 150px;" />
      <a-skeleton-line :widths="['60%']" />
      <a-skeleton-line :rows="2" />
    </a-skeleton>
  </a-card>
</template>
```

### 表格

表格骨架屏。

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-line :widths="['100%', '100%', '100%', '100%']" :rows="5" />
  </a-skeleton>
</template>
```

### 加载状态

配合加载状态使用。

```vue
<script setup lang="ts">
let loading = $ref(true)
const data = $ref<any[]>([])

onMounted(() => {
  setTimeout(() => {
    data = [
      { id: 1, title: '标题 1', content: '内容 1' },
      { id: 2, title: '标题 2', content: '内容 2' },
    ]
    loading = false
  }, 2000)
})
</script>

<template>
  <a-skeleton v-if="loading" :animation="true">
    <a-skeleton-line :rows="3" />
  </a-skeleton>
  
  <div v-else>
    <div v-for="item in data" :key="item.id">
      <h3>{{ item.title }}</h3>
      <p>{{ item.content }}</p>
    </div>
  </div>
</template>
```

## API

### Skeleton Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| animation | 是否开启动画 | `boolean` | `true` |
| loading | 是否显示骨架屏（true 时显示占位，false 时显示子内容） | `boolean` | `-` |

### SkeletonLine Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| rows | 行数 | `number` | `1` |
| widths | 每行宽度 | `string[]` | `['40%']` |
| line-height | 行高 | `number \| string` | `-` |
| line-spacing | 行间距 | `number` | `-` |

### SkeletonShape Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| shape | 形状 | `'square' \| 'circle'` | `'square'` |
| size | 尺寸 | `'small' \| 'medium' \| 'large' \| number` | `'medium'` |

### Skeleton Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| default | 加载完成后显示的内容 | - |

## 最佳实践

### 1. 列表加载

```vue
<script setup lang="ts">
let loading = $ref(true)
const list = $ref<any[]>([])

onMounted(async () => {
  list = await fetchList()
  loading = false
})
</script>

<template>
  <a-list>
    <a-skeleton v-if="loading" :animation="true">
      <a-skeleton-line v-for="i in 5" :key="i" :widths="['100%']" :line-height="60" />
    </a-skeleton>
    
    <a-list-item v-else v-for="item in list" :key="item.id">
      {{ item.title }}
    </a-list-item>
  </a-list>
</template>
```

### 2. 文章详情

```vue
<script setup lang="ts">
let loading = $ref(true)
const article = $ref({
  title: '',
  content: '',
  author: '',
  date: '',
})

onMounted(async () => {
  article = await fetchArticle()
  loading = false
})
</script>

<template>
  <a-skeleton v-if="loading" :animation="true">
    <a-space :size="16">
      <a-skeleton-shape shape="circle" />
      <a-skeleton-line :widths="['200px']" />
    </a-space>
    <a-skeleton-line :widths="['60%']" :line-height="32" class="mt-4" />
    <a-skeleton-line :rows="5" class="mt-4" />
  </a-skeleton>
  
  <article v-else>
    <div class="flex items-center gap-4 mb-4">
      <a-avatar>{{ article.author[0] }}</a-avatar>
      <div>
        <div class="font-medium">{{ article.author }}</div>
        <div class="text-sm text-gray-500">{{ article.date }}</div>
      </div>
    </div>
    <h1 class="text-2xl font-bold mb-4">{{ article.title }}</h1>
    <div>{{ article.content }}</div>
  </article>
</template>
```

### 3. 表格加载

```vue
<script setup lang="ts">
let loading = $ref(true)
const data = $ref<any[]>([])

onMounted(async () => {
  data = await fetchData()
  loading = false
})
</script>

<template>
  <a-table :data="loading ? [] : data" :loading="loading">
    <a-skeleton #tbody v-if="loading" :animation="true">
      <tr v-for="i in 5" :key="i">
        <td v-for="j in 4" :key="j">
          <a-skeleton-line :widths="['80%']" />
        </td>
      </tr>
    </a-skeleton>
    
    <template v-else>
      <a-table-column title="姓名" data-index="name" />
      <a-table-column title="年龄" data-index="age" />
      <a-table-column title="邮箱" data-index="email" />
      <a-table-column title="地址" data-index="address" />
    </template>
  </a-table>
</template>
```

### 4. 卡片列表

```vue
<script setup lang="ts">
let loading = $ref(true)
const cards = $ref<any[]>([])

onMounted(async () => {
  cards = await fetchCards()
  loading = false
})
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="(card, index) in (loading ? 4 : cards)" :key="index" :span="6">
      <a-card class="mb-4">
        <a-skeleton v-if="loading" :animation="true">
          <a-skeleton-shape style="width: 100%; height: 120px;" />
          <a-skeleton-line :widths="['60%']" class="mt-2" />
          <a-skeleton-line :widths="['40%']" />
        </a-skeleton>
        
        <template v-else>
          <img :src="card.image" class="w-full h-30 object-cover" />
          <div class="mt-2 font-medium">{{ card.title }}</div>
          <div class="text-sm text-gray-500">{{ card.subtitle }}</div>
        </template>
      </a-card>
    </a-col>
  </a-row>
</template>
```

## 常见问题

### 1. 如何自定义骨架屏样式？

```vue
<template>
  <a-skeleton :animation="true">
    <a-skeleton-line
      :widths="['100%']"
      :line-height="24"
      :line-spacing="8"
    />
  </a-skeleton>
</template>
```

### 2. 如何实现多列布局的骨架屏？

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="12">
      <a-skeleton :animation="true">
        <a-skeleton-line :rows="3" />
      </a-skeleton>
    </a-col>
    <a-col :span="12">
      <a-skeleton :animation="true">
        <a-skeleton-shape style="width: 100%; height: 100px;" />
      </a-skeleton>
    </a-col>
  </a-row>
</template>
```

### 3. 如何根据内容动态调整骨架屏？

```vue
<script setup lang="ts">
interface Props {
  type: 'list' | 'card' | 'table'
}

const props = defineProps<Props>()
</script>

<template>
  <a-skeleton :animation="true">
    <template v-if="type === 'list'">
      <a-skeleton-line v-for="i in 5" :key="i" :widths="['100%']" :line-height="40" />
    </template>
    
    <template v-else-if="type === 'card'">
      <a-skeleton-shape style="width: 100%; height: 150px;" />
      <a-skeleton-line :widths="['60%']" class="mt-2" />
      <a-skeleton-line :rows="2" />
    </template>
    
    <template v-else-if="type === 'table'">
      <a-skeleton-line :rows="5" :widths="['25%', '25%', '25%', '25%']" />
    </template>
  </a-skeleton>
</template>
```

### 4. 骨架屏的动画类型有哪些？

```vue
<template>
  <!-- 渐变动画（默认） -->
  <a-skeleton animation="gradient">
    <a-skeleton-line :rows="3" />
  </a-skeleton>
  
  <!-- 闪烁动画 -->
  <a-skeleton animation="blink">
    <a-skeleton-line :rows="3" />
  </a-skeleton>
  
  <!-- 关闭动画 -->
  <a-skeleton :animation="false">
    <a-skeleton-line :rows="3" />
  </a-skeleton>
</template>
```

## 与其他组件的配合

### 配合 Spin 使用

```vue
<script setup lang="ts">
let loading = $ref(true)
const data = $ref<any>(null)

onMounted(async () => {
  data = await fetchData()
  loading = false
})
</script>

<template>
  <a-spin :loading="loading" tip="加载中...">
    <a-skeleton v-if="loading" :animation="true">
      <a-skeleton-line :rows="3" />
    </a-skeleton>
    
    <div v-else>
      {{ data }}
    </div>
  </a-spin>
</template>
```

### 配合 Card 使用

```vue
<template>
  <a-card :loading="loading">
    <template v-if="!loading">
      <div class="text-lg font-medium">标题</div>
      <div class="mt-2">内容描述</div>
    </template>
  </a-card>
</template>

<script setup lang="ts">
const loading = $ref(true)
</script>
```

### 配合 Tabs 使用

```vue
<script setup lang="ts">
let activeTab = $ref('1')
let loading = $ref(true)

const tabData = $ref<Record<string, any>>({
  '1': null,
  '2': null,
})

watch(activeTab, async (val) => {
  if (!tabData[val]) {
    loading = true
    tabData[val] = await fetchData(val)
    loading = false
  }
}, { immediate: true })
</script>

<template>
  <a-tabs v-model:active-key="activeTab">
    <a-tab-pane key="1" title="标签 1">
      <a-skeleton v-if="loading" :animation="true">
        <a-skeleton-line :rows="3" />
      </a-skeleton>
      <div v-else>{{ tabData['1'] }}</div>
    </a-tab-pane>
    
    <a-tab-pane key="2" title="标签 2">
      <a-skeleton v-if="loading" :animation="true">
        <a-skeleton-line :rows="3" />
      </a-skeleton>
      <div v-else>{{ tabData['2'] }}</div>
    </a-tab-pane>
  </a-tabs>
</template>
```
