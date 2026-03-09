# Link 链接

文字超链接。

## 何时使用

- 需要跳转至外链或内部页面时。
- 需要标记文本内容并允许用户点击跳转时。

## 代码示例

### 基础用法

基础的文字链接用法。

```vue
<template>
  <a-space>
    <a-link href="https://arco.design" target="_blank">跳转到 Arco Design</a-link>
    <a-link>不跳转</a-link>
  </a-space>
</template>
```

### 不同状态

不同状态的链接。

```vue
<template>
  <a-space>
    <a-link status="normal">普通链接</a-link>
    <a-link status="warning">警告链接</a-link>
    <a-link status="success">成功链接</a-link>
    <a-link status="danger">危险链接</a-link>
  </a-space>
</template>
```

### 可点击

可点击但无跳转的链接。

```vue
<script setup lang="ts">
function handleClick() {
  Message.info('点击了链接')
}
</script>

<template>
  <a-link @click="handleClick">点击触发事件</a-link>
</template>
```

### 图标

带图标的链接。

```vue
<template>
  <a-space>
    <a-link>
      <template #icon><i class="icon-park-outline:link" /></template>
      链接图标在左
    </a-link>
    <a-link :icon="true">
      <template #icon><i class="icon-park-outline:link" /></template>
      链接图标在右
    </a-link>
  </a-space>
</template>
```

### 悬浮态

悬浮时显示下划线。

```vue
<template>
  <a-space>
    <a-link hoverable="color">仅变色</a-link>
    <a-link hoverable="underline">仅下划线</a-link>
    <a-link hoverable="always">总是下划线</a-link>
  </a-space>
</template>
```

### 禁用

禁用状态。

```vue
<template>
  <a-link disabled>禁用链接</a-link>
</template>
```

### 加载中

加载状态。

```vue
<template>
  <a-link :loading="true">加载中</a-link>
</template>
```

## API

### Link Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| href | 链接地址 | `string` | `-` |
| status | 状态 | `'normal' \| 'warning' \| 'success' \| 'danger'` | `'normal'` |
| hoverable | 悬浮态样式 | `'color' \| 'underline' \| 'always' \| 'none'` | `'color'` |
| icon | 是否显示图标 | `boolean` | `false` |
| loading | 是否为加载状态 | `boolean` | `false` |
| disabled | 是否禁用 | `boolean` | `false` |
| target | 链接打开方式 | `'_blank' \| '_self' \| '_parent' \| '_top'` | `-` |

### Link Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| click | 点击时触发 | ev: `Event` |

### Link Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | - |
| default | 内容 | - |

## 最佳实践

### 1. 外部链接

```vue
<template>
  <a-link href="https://example.com" target="_blank">
    <template #icon><i class="icon-park-outline:link" /></template>
    外部链接
  </a-link>
</template>
```

### 2. 内部路由跳转

```vue
<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

function handleClick() {
  router.push('/about')
}
</script>

<template>
  <a-link @click="handleClick">关于我们</a-link>
</template>
```

### 3. 操作按钮

```vue
<script setup lang="ts">
function handleEdit() {
  Message.info('编辑')
}

function handleDelete() {
  Message.info('删除')
}
</script>

<template>
  <a-space>
    <a-link status="normal" @click="handleEdit">编辑</a-link>
    <a-link status="danger" @click="handleDelete">删除</a-link>
  </a-space>
</template>
```

## 常见问题

### 1. 如何阻止默认跳转？

使用 `@click.prevent`：

```vue
<template>
  <a-link href="https://example.com" @click.prevent="handleClick">
    不跳转
  </a-link>
</template>
```

### 2. 如何在新窗口打开？

设置 `target="_blank"`：

```vue
<template>
  <a-link href="https://example.com" target="_blank">
    新窗口打开
  </a-link>
</template>
```

## 与其他组件的配合

### 配合表格使用

```vue
<template>
  <a-table :data="data">
    <template #name="{ record }">
      <a-link @click="handleView(record)">{{ record.name }}</a-link>
    </template>
    <template #operation="{ record }">
      <a-space>
        <a-link @click="handleEdit(record)">编辑</a-link>
        <a-link status="danger" @click="handleDelete(record)">删除</a-link>
      </a-space>
    </template>
  </a-table>
</template>
```

### 配合面包屑使用

```vue
<template>
  <a-breadcrumb>
    <a-breadcrumb-item>
      <a-link>首页</a-link>
    </a-breadcrumb-item>
    <a-breadcrumb-item>
      <a-link>列表</a-link>
    </a-breadcrumb-item>
    <a-breadcrumb-item>详情</a-breadcrumb-item>
  </a-breadcrumb>
</template>
```
