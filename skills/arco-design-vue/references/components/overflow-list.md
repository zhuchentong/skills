# OverflowList 折叠列表组件

OverflowList 组件用于在空间不足时自动折叠列表项。

## 目录

- [基础用法](#基础用法)
- [配置选项](#配置选项)
- [最佳实践](#最佳实践)

## 基础用法

### 简单折叠列表

```vue
<template>
  <div style="width: 300px">
    <a-overflow-list>
      <a-tag v-for="item in items" :key="item">{{ item }}</a-tag>
    </a-overflow-list>
  </div>
</template>

<script setup lang="ts">
const items = ref(['标签1', '标签2', '标签3', '标签4', '标签5'])
</script>
```

### 从末尾折叠

```vue
<template>
  <a-overflow-list from="end">
    <a-tag v-for="item in items" :key="item">{{ item }}</a-tag>
  </a-overflow-list>
</template>
```

## 配置选项

### 最少显示数量

```vue
<template>
  <a-overflow-list :min="2">
    <a-tag v-for="item in items" :key="item">{{ item }}</a-tag>
  </a-overflow-list>
</template>
```

### 边距设置

```vue
<template>
  <a-overflow-list :margin="16">
    <a-tag v-for="item in items" :key="item">{{ item }}</a-tag>
  </a-overflow-list>
</template>
```

### 监听变化

```vue
<template>
  <a-overflow-list @change="handleChange">
    <a-tag v-for="item in items" :key="item">{{ item }}</a-tag>
  </a-overflow-list>
</template>

<script setup lang="ts">
const items = ref(['A', 'B', 'C', 'D', 'E'])

const handleChange = (hiddenCount: number) => {
  console.log('隐藏数量:', hiddenCount)
}
</script>
```

## 最佳实践

### 1. 标签列表

```vue
<template>
  <div class="tag-list-page">
    <h3>文章标签</h3>
    <a-overflow-list :min="3">
      <a-tag
        v-for="tag in tags"
        :key="tag.id"
        :color="tag.color"
        closable
        @close="removeTag(tag)"
      >
        {{ tag.name }}
      </a-tag>
    </a-overflow-list>
  </div>
</template>

<script setup lang="ts">
const tags = ref([
  { id: 1, name: 'Vue', color: 'arcoblue' },
  { id: 2, name: 'React', color: 'green' },
  { id: 3, name: 'TypeScript', color: 'orange' },
  { id: 4, name: 'JavaScript', color: 'purple' },
  { id: 5, name: 'CSS', color: 'cyan' }
])

const removeTag = (tag: any) => {
  const index = tags.value.findIndex(t => t.id === tag.id)
  if (index > -1) tags.value.splice(index, 1)
}
</script>
```

### 2. 面包屑导航

```vue
<template>
  <div class="breadcrumb-overflow">
    <a-overflow-list :min="2" from="start">
      <a-breadcrumb>
        <a-breadcrumb-item v-for="item in crumbs" :key="item.path">
          <a-link :href="item.path">{{ item.title }}</a-link>
        </a-breadcrumb-item>
      </a-breadcrumb>
    </a-overflow-list>
  </div>
</template>

<script setup lang="ts">
const crumbs = ref([
  { path: '/', title: '首页' },
  { path: '/products', title: '产品' },
  { path: '/products/electronics', title: '电子产品' },
  { path: '/products/electronics/phones', title: '手机' },
  { path: '/products/electronics/phones/iphone', title: 'iPhone' }
])
</script>
```

### 3. 用户列表

```vue
<template>
  <div class="user-list-overflow">
    <a-overflow-list :min="1">
      <a-avatar
        v-for="user in users"
        :key="user.id"
        :style="{ backgroundColor: user.color }"
      >
        {{ user.name.charAt(0) }}
      </a-avatar>
    </a-overflow-list>
  </div>
</template>

<script setup lang="ts">
const users = ref([
  { id: 1, name: '张三', color: '#3370ff' },
  { id: 2, name: '李四', color: '#00b42a' },
  { id: 3, name: '王五', color: '#ff7d00' },
  { id: 4, name: '赵六', color: '#722ed1' },
  { id: 5, name: '钱七', color: '#f53f3f' }
])
</script>

<style scoped>
.user-list-overflow :deep(.arco-avatar) {
  margin-right: -8px;
  border: 2px solid white;
}
</style>
```

### 4. 标签页溢出

```vue
<template>
  <div class="tabs-overflow">
    <a-overflow-list :min="3" @change="handleOverflowChange">
      <div
        v-for="tab in tabs"
        :key="tab.key"
        :class="['tab-item', { active: activeKey === tab.key }]"
        @click="activeKey = tab.key"
      >
        {{ tab.title }}
        <i
          v-if="tab.closable"
          class="icon-park-outline:close"
          @click.stop="closeTab(tab)"
        />
      </div>
    </a-overflow-list>
  </div>
</template>

<script setup lang="ts">
const activeKey = ref('tab1')
const tabs = ref([
  { key: 'tab1', title: '首页', closable: false },
  { key: 'tab2', title: '文档', closable: true },
  { key: 'tab3', title: '设置', closable: true },
  { key: 'tab4', title: '关于', closable: true },
  { key: 'tab5', title: '帮助', closable: true }
])

const closeTab = (tab: any) => {
  const index = tabs.value.findIndex(t => t.key === tab.key)
  if (index > -1) tabs.value.splice(index, 1)
}

const handleOverflowChange = (count: number) => {
  console.log('溢出数量:', count)
}
</script>

<style scoped>
.tab-item {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 8px 16px;
  background: var(--color-fill-2);
  border-radius: 4px;
  cursor: pointer;
}

.tab-item.active {
  background: var(--color-primary);
  color: white;
}

.tab-item .icon-park-outline:close {
  font-size: 12px;
}
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| min | 最少显示数量 | `number` | `0` |
| margin | 元素间距 | `number` | `8` |
| from | 折叠方向 | `'start' \| 'end'` | `'start'` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 折叠数量变化时触发 | `hiddenCount: number` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| default | 列表内容 |

## 相关资源

- [官方文档](https://arco.design/vue/component/overflow)
