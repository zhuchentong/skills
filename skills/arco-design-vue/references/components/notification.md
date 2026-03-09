# Notification 通知提醒框

全局展示通知提醒信息。

## 何时使用

- 在系统四个角显示通知提醒信息。经常用于以下场景：
  - 较为复杂的通知内容。
  - 主动推送的通知，如服务端主动推送的信息。

## 代码示例

### 基础用法

基础通知。

```vue
<template>
  <a-space>
    <a-button @click="showNotification('info')">信息</a-button>
    <a-button @click="showNotification('success')">成功</a-button>
    <a-button @click="showNotification('warning')">警告</a-button>
    <a-button @click="showNotification('error')">错误</a-button>
  </a-space>
</template>

<script setup lang="ts">
function showNotification(type: 'info' | 'success' | 'warning' | 'error') {
  Notification[type]({
    title: '标题',
    content: '这是一条通知消息',
  })
}
</script>
```

### 位置

通知位置。

```vue
<template>
  <a-space>
    <a-button @click="showNotification('topLeft')">左上</a-button>
    <a-button @click="showNotification('topRight')">右上</a-button>
    <a-button @click="showNotification('bottomLeft')">左下</a-button>
    <a-button @click="showNotification('bottomRight')">右下</a-button>
  </a-space>
</template>

<script setup lang="ts">
function showNotification(position: 'topLeft' | 'topRight' | 'bottomLeft' | 'bottomRight') {
  Notification.success({
    title: '标题',
    content: `这是一条${position}的通知消息`,
    position,
  })
}
</script>
```

### 自定义时长

自定义通知持续时间。

```vue
<template>
  <a-space>
    <a-button @click="showNotification(3000)">3秒</a-button>
    <a-button @click="showNotification(5000)">5秒</a-button>
    <a-button @click="showNotification(0)">不自动关闭</a-button>
  </a-space>
</template>

<script setup lang="ts">
function showNotification(duration: number) {
  Notification.info({
    title: '标题',
    content: `持续 ${duration}ms`,
    duration,
  })
}
</script>
```

### 可关闭

显示关闭按钮。

```vue
<template>
  <a-button @click="showNotification">可关闭的通知</a-button>
</template>

<script setup lang="ts">
function showNotification() {
  Notification.info({
    title: '标题',
    content: '这是一条可关闭的通知',
    closable: true,
  })
}
</script>
```

### 自定义内容

自定义通知内容。

```vue
<template>
  <a-button @click="showNotification">自定义内容</a-button>
</template>

<script setup lang="ts">
function showNotification() {
  Notification.success({
    title: '操作成功',
    content: '数据已成功保存到服务器',
    duration: 3000,
  })
}
</script>
```

### 更新通知

更新已有的通知。

```vue
<template>
  <a-button @click="updateNotification">更新通知</a-button>
</template>

<script setup lang="ts">
function updateNotification() {
  const notification = Notification.info({
    title: '正在处理',
    content: '请稍候...',
    duration: 0,
  })
  
  setTimeout(() => {
    Notification.update(notification, {
      title: '处理完成',
      content: '操作已成功完成',
      type: 'success',
      duration: 3000,
    })
  }, 2000)
}
</script>
```

### 关闭通知

手动关闭通知。

```vue
<template>
  <a-button @click="closeNotification">关闭通知</a-button>
</template>

<script setup lang="ts">
let notification: any = null

function closeNotification() {
  notification = Notification.info({
    title: '标题',
    content: '这是一条通知',
    duration: 0,
  })
  
  setTimeout(() => {
    Notification.remove(notification)
  }, 2000)
}
</script>
```

### 全局配置

全局配置通知。

```vue
<template>
  <a-button @click="showNotification">显示通知</a-button>
</template>

<script setup lang="ts">
// 在应用入口配置
Notification.config({
  position: 'topRight',
  duration: 3000,
  maxCount: 3,
})

function showNotification() {
  Notification.info({
    title: '标题',
    content: '这是一条通知',
  })
}
</script>
```

## API

### Notification Methods

| 方法名 | 说明 | 参数 |
|--------|------|------|
| Notification.info | 信息通知 | `NotificationConfig` |
| Notification.success | 成功通知 | `NotificationConfig` |
| Notification.warning | 警告通知 | `NotificationConfig` |
| Notification.error | 错误通知 | `NotificationConfig` |
| Notification.clear | 清除所有通知 | - |
| Notification.remove | 移除指定通知 | id: `string \| number` |
| Notification.update | 更新通知 | id: `string \| number`, config: `NotificationConfig` |
| Notification.config | 全局配置 | `NotificationConfig` |

### NotificationConfig

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| id | 通知唯一标识 | `string \| number` | `-` |
| title | 标题 | `string \| VNode` | `-` |
| content | 内容 | `string \| VNode` | `-` |
| type | 类型 | `'info' \| 'success' \| 'warning' \| 'error'` | `-` |
| duration | 自动关闭延时，设为 0 时不自动关闭 | `number` | `3000` |
| position | 位置 | `'topLeft' \| 'topRight' \| 'bottomLeft' \| 'bottomRight'` | `'topRight'` |
| closable | 是否显示关闭按钮 | `boolean` | `true` |
| show-icon | 是否显示图标 | `boolean` | `true` |
| reset-on-update | 更新时是否重置计时器 | `boolean` | `true` |
| maxCount | 最大显示数量 | `number` | `-` |

### Notification 全局配置

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| position | 位置 | `'topLeft' \| 'topRight' \| 'bottomLeft' \| 'bottomRight'` | `'topRight'` |
| duration | 自动关闭延时 | `number` | `3000` |
| maxCount | 最大显示数量 | `number` | `-` |

## 最佳实践

### 1. 操作成功通知

```vue
<script setup lang="ts">
async function handleSubmit() {
  try {
    await submitForm()
    Notification.success({
      title: '提交成功',
      content: '表单数据已保存',
    })
  }
  catch (error) {
    Notification.error({
      title: '提交失败',
      content: '请稍后重试',
    })
  }
}
</script>
```

### 2. 系统通知

```vue
<script setup lang="ts">
function showSystemNotification() {
  Notification.info({
    title: '系统维护通知',
    content: '系统将于今晚 22:00 进行维护，届时将暂停服务',
    duration: 0,
    closable: true,
  })
}
</script>
```

### 3. 进度通知

```vue
<script setup lang="ts">
async function uploadFile() {
  const notification = Notification.info({
    title: '上传中',
    content: '正在上传文件，请稍候...',
    duration: 0,
    closable: false,
  })
  
  try {
    await upload()
    Notification.update(notification, {
      title: '上传成功',
      content: '文件已上传完成',
      type: 'success',
      duration: 3000,
    })
  }
  catch (error) {
    Notification.update(notification, {
      title: '上传失败',
      content: '文件上传失败，请重试',
      type: 'error',
      duration: 3000,
    })
  }
}
</script>
```

### 4. 批量操作通知

```vue
<script setup lang="ts">
async function batchOperation() {
  const notification = Notification.info({
    title: '批量操作',
    content: '正在处理 0/10',
    duration: 0,
  })
  
  for (let i = 0; i < 10; i++) {
    await processItem(i)
    Notification.update(notification, {
      content: `正在处理 ${i + 1}/10`,
    })
  }
  
  Notification.update(notification, {
    title: '操作完成',
    content: '所有项目已处理完成',
    type: 'success',
    duration: 3000,
  })
}
</script>
```

## 常见问题

### 1. 如何让通知不自动关闭？

设置 `duration: 0`：

```vue
<script setup lang="ts">
function showNotification() {
  Notification.info({
    title: '标题',
    content: '这条通知不会自动关闭',
    duration: 0,
  })
}
</script>
```

### 2. 如何在通知中显示 HTML？

使用 `VNode`：

```vue
<script setup lang="ts">
import { h } from 'vue'

function showNotification() {
  Notification.info({
    title: '标题',
    content: h('div', [
      h('p', '第一行'),
      h('p', '第二行'),
    ]),
  })
}
</script>
```

### 3. 如何控制通知的最大数量？

全局配置 `maxCount`：

```vue
<script setup lang="ts">
Notification.config({
  maxCount: 3,
})
</script>
```

### 4. 如何关闭所有通知？

使用 `Notification.clear()`：

```vue
<script setup lang="ts">
function clearAll() {
  Notification.clear()
}
</script>
```

## 与其他组件的配合

### 配合异步操作

```vue
<script setup lang="ts">
async function fetchData() {
  const notification = Notification.info({
    title: '加载中',
    content: '正在获取数据...',
    duration: 0,
    closable: false,
  })
  
  try {
    const data = await fetch('/api/data')
    Notification.update(notification, {
      title: '加载成功',
      content: `获取到 ${data.length} 条数据`,
      type: 'success',
      duration: 3000,
    })
  }
  catch (error) {
    Notification.update(notification, {
      title: '加载失败',
      content: '数据获取失败',
      type: 'error',
      duration: 3000,
    })
  }
}
</script>
```

### 配合表单提交

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  email: '',
})

async function handleSubmit() {
  const notification = Notification.info({
    title: '提交中',
    content: '正在提交表单...',
    duration: 0,
  })
  
  try {
    await submitForm(form)
    Notification.update(notification, {
      title: '提交成功',
      content: '表单已提交',
      type: 'success',
    })
  }
  catch (error) {
    Notification.update(notification, {
      title: '提交失败',
      content: error.message,
      type: 'error',
    })
  }
}
</script>
```

### 配合文件上传

```vue
<script setup lang="ts">
async function handleUpload(file: File) {
  const notification = Notification.info({
    title: '上传中',
    content: `正在上传 ${file.name}`,
    duration: 0,
  })
  
  try {
    await uploadFile(file)
    Notification.update(notification, {
      title: '上传成功',
      content: `${file.name} 已上传`,
      type: 'success',
    })
  }
  catch (error) {
    Notification.update(notification, {
      title: '上传失败',
      content: `${file.name} 上传失败`,
      type: 'error',
    })
  }
}
</script>
```

## Notification vs Message

| 特性 | Notification | Message |
|------|-------------|---------|
| 位置 | 四个角落 | 顶部中央 |
| 内容复杂度 | 较复杂，支持标题和内容 | 简单，仅文本 |
| 持续时间 | 通常较长 | 通常较短 |
| 交互性 | 支持更多交互 | 基本无交互 |
| 适用场景 | 系统通知、复杂消息 | 操作反馈、简单提示 |
