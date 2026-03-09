# Breadcrumb 面包屑

显示当前页面在系统层级结构中的位置，并可向上返回。

## 何时使用

- 当系统拥有超过两级以上的层级结构时。
- 当需要告知用户当前所在位置时。
- 当需要向上返回时。

## 代码示例

### 基础用法

基础面包屑。

```vue
<template>
  <a-breadcrumb>
    <a-breadcrumb-item>首页</a-breadcrumb-item>
    <a-breadcrumb-item>列表</a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 自定义分隔符

自定义分隔符。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-breadcrumb>
      <template #separator>
        <i class="icon-park-outline:right" />
      </template>
      <a-breadcrumb-item>首页</a-breadcrumb-item>
      <a-breadcrumb-item>列表</a-breadcrumb-item>
      <a-breadcrumb-item>详情</a-breadcrumb-item>
    </a-breadcrumb>

    <a-breadcrumb>
      <template #separator>|</template>
      <a-breadcrumb-item>首页</a-breadcrumb-item>
      <a-breadcrumb-item>列表</a-breadcrumb-item>
      <a-breadcrumb-item>详情</a-breadcrumb-item>
    </a-breadcrumb>
  </a-space>
</template>
```

### 下拉菜单

带下拉菜单的面包屑。

```vue
<template>
  <a-breadcrumb>
    <a-breadcrumb-item>
      <a-dropdown>
        <span>首页</span>
        <template #content>
          <a-doption>首页 1</a-doption>
          <a-doption>首页 2</a-doption>
        </template>
      </a-dropdown>
    </a-breadcrumb-item>
    <a-breadcrumb-item>列表</a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 图标

带图标的面包屑。

```vue
<template>
  <a-breadcrumb>
    <a-breadcrumb-item>
      <template #icon><i class="icon-park-outline:home" /></template>
      首页
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      <template #icon><i class="icon-park-outline:list" /></template>
      列表
    </a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 链接

带链接的面包屑。

```vue
<template>
  <a-breadcrumb>
    <a-breadcrumb-item>
      <a-link href="/">首页</a-link>
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      <a-link href="/list">列表</a-link>
    </a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 可点击

可点击的面包屑。

```vue
<script setup lang="ts">
function handleClick(item: string) {
  Message.info(`点击了 ${item}`)
}
</script>

<template>
  <a-breadcrumb>
    <a-breadcrumb-item @click="handleClick('首页')">首页</a-breadcrumb-item>
    <a-breadcrumb-item @click="handleClick('列表')">列表</a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 最大宽度

设置最大宽度，超出后显示省略号。

```vue
<template>
  <a-breadcrumb :max-width="200">
    <a-breadcrumb-item>
      这是一个很长的首页标题
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      这是一个很长的列表标题
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      这是一个很长的详情标题
    </a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

## API

### Breadcrumb Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| max-width | 最大宽度 | `number` | `-` |

### BreadcrumbItem Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| droplist | 下拉菜单的内容 | `VNode` | `-` |

### Breadcrumb Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| separator | 分隔符 | - |

### BreadcrumbItem Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | - |
| default | 内容 | - |

## 最佳实践

### 1. 与 Vue Router 配合

```vue
<script setup lang="ts">
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const breadcrumbs = computed(() => {
  return route.matched
    .filter(r => r.meta.title)
    .map(r => ({
      title: r.meta.title as string,
      path: r.path,
    }))
})

function handleNavigate(path: string) {
  router.push(path)
}
</script>

<template>
  <a-breadcrumb>
    <a-breadcrumb-item
      v-for="(item, index) in breadcrumbs"
      :key="item.path"
    >
      <span
        v-if="index === breadcrumbs.length - 1"
        class="text-gray-500"
      >
        {{ item.title }}
      </span>
      <a-link
        v-else
        @click="handleNavigate(item.path)"
      >
        {{ item.title }}
      </a-link>
    </a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 2. 动态面包屑

```vue
<script setup lang="ts">
interface BreadcrumbItem {
  title: string
  path?: string
}

const breadcrumbs = $ref<BreadcrumbItem[]>([
  { title: '首页', path: '/' },
  { title: '系统管理', path: '/system' },
  { title: '用户管理' },
])

function handleNavigate(path: string) {
  console.log('导航到:', path)
}
</script>

<template>
  <a-breadcrumb>
    <a-breadcrumb-item
      v-for="(item, index) in breadcrumbs"
      :key="index"
    >
      <span
        v-if="!item.path || index === breadcrumbs.length - 1"
        class="text-gray-500"
      >
        {{ item.title }}
      </span>
      <a-link
        v-else
        @click="handleNavigate(item.path)"
      >
        {{ item.title }}
      </a-link>
    </a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 3. 带图标的面包屑

```vue
<script setup lang="ts">
const breadcrumbs = $ref([
  { title: '首页', icon: 'home', path: '/' },
  { title: '列表', icon: 'list', path: '/list' },
  { title: '详情', icon: 'file' },
])
</script>

<template>
  <a-breadcrumb>
    <a-breadcrumb-item
      v-for="(item, index) in breadcrumbs"
      :key="index"
    >
      <template #icon>
        <i :class="`icon-park-outline:${item.icon}`" />
      </template>
      {{ item.title }}
    </a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

## 常见问题

### 1. 如何让最后一项不可点击？

最后一项不设置链接或点击事件：

```vue
<template>
  <a-breadcrumb>
    <a-breadcrumb-item>
      <a-link href="/">首页</a-link>
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      <a-link href="/list">列表</a-link>
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      <span class="text-gray-500">详情</span>
    </a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 2. 如何自定义分隔符样式？

使用 CSS 自定义：

```vue
<template>
  <a-breadcrumb class="custom-breadcrumb">
    <a-breadcrumb-item>首页</a-breadcrumb-item>
    <a-breadcrumb-item>列表</a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>

<style scoped>
.custom-breadcrumb :deep(.arco-breadcrumb-separator) {
  color: #3370ff;
  margin: 0 8px;
}
</style>
```

### 3. 如何隐藏某个面包屑项？

使用 `v-if` 控制：

```vue
<script setup lang="ts">
const showList = $ref(true)
</script>

<template>
  <a-breadcrumb>
    <a-breadcrumb-item>首页</a-breadcrumb-item>
    <a-breadcrumb-item v-if="showList">列表</a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

### 4. 如何处理超长的面包屑？

设置 `max-width`：

```vue
<template>
  <a-breadcrumb :max-width="150">
    <a-breadcrumb-item>
      这是一个很长的标题
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      另一个很长的标题
    </a-breadcrumb-item>
  </a-breadcrumb>
</template>
```

## 与其他组件的配合

### 配合页面头部使用

```vue
<template>
  <div class="page-header">
    <a-breadcrumb>
      <a-breadcrumb-item>首页</a-breadcrumb-item>
      <a-breadcrumb-item>列表</a-breadcrumb-item>
      <a-breadcrumb-item>详情</a-breadcrumb-item>
    </a-breadcrumb>
    <h1 class="page-title">页面标题</h1>
  </div>
</template>

<style scoped>
.page-header {
  padding: 16px;
  background: #fff;
  border-bottom: 1px solid #e5e6eb;
}

.page-title {
  margin: 16px 0 0 0;
  font-size: 20px;
  font-weight: 500;
}
</style>
```

### 配合卡片使用

```vue
<template>
  <a-card>
    <template #title>
      <a-breadcrumb>
        <a-breadcrumb-item>首页</a-breadcrumb-item>
        <a-breadcrumb-item>列表</a-breadcrumb-item>
        <a-breadcrumb-item>详情</a-breadcrumb-item>
      </a-breadcrumb>
    </template>
    <!-- 卡片内容 -->
  </a-card>
</template>
```

### 配合 Layout 使用

```vue
<script setup lang="ts">
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const breadcrumbs = computed(() => {
  return route.matched
    .filter(r => r.meta.title)
    .map(r => ({
      title: r.meta.title as string,
      path: r.path,
    }))
})
</script>

<template>
  <a-layout>
    <a-layout-header>
      <a-breadcrumb>
        <a-breadcrumb-item
          v-for="(item, index) in breadcrumbs"
          :key="item.path"
        >
          <a-link
            v-if="index < breadcrumbs.length - 1"
            @click="router.push(item.path)"
          >
            {{ item.title }}
          </a-link>
          <span v-else>{{ item.title }}</span>
        </a-breadcrumb-item>
      </a-breadcrumb>
    </a-layout-header>
    <a-layout-content>
      <router-view />
    </a-layout-content>
  </a-layout>
</template>
```
