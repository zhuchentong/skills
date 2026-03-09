# Scrollbar 滚动条组件

Scrollbar 组件用于自定义滚动条样式。

## 目录

- [基础用法](#基础用法)
- [滚动条类型](#滚动条类型)
- [最佳实践](#最佳实践)

## 基础用法

### 简单滚动条

```vue
<template>
  <a-scrollbar class="scroll-container">
    <div style="height: 1000px; padding: 20px;">
      <p v-for="i in 50" :key="i">内容 {{ i }}</p>
    </div>
  </a-scrollbar>
</template>

<style scoped>
.scroll-container {
  height: 300px;
  border: 1px solid var(--color-border);
  border-radius: 4px;
}
</style>
```

### 隐藏滚动条

```vue
<template>
  <a-scrollbar hide>
    <div style="height: 1000px">
      <p v-for="i in 50" :key="i">内容 {{ i }}</p>
    </div>
  </a-scrollbar>
</template>
```

## 滚动条类型

### 嵌入型（默认）

```vue
<template>
  <a-scrollbar type="embed" class="scroll-container">
    <div style="height: 1000px">
      <p v-for="i in 50" :key="i">内容 {{ i }}</p>
    </div>
  </a-scrollbar>
</template>
```

### 轨道型

```vue
<template>
  <a-scrollbar type="track" class="scroll-container">
    <div style="height: 1000px">
      <p v-for="i in 50" :key="i">内容 {{ i }}</p>
    </div>
  </a-scrollbar>
</template>
```

### 禁用方向

```vue
<template>
  <a-scrollbar disable-horizontal>
    <div style="width: 2000px; height: 1000px">
      <p v-for="i in 50" :key="i">内容 {{ i }}</p>
    </div>
  </a-scrollbar>
</template>
```

### 方法调用

```vue
<template>
  <a-space direction="vertical">
    <a-space>
      <a-button @click="scrollToTop">滚动到顶部</a-button>
      <a-button @click="scrollToBottom">滚动到底部</a-button>
    </a-space>
    
    <a-scrollbar ref="scrollbarRef" class="scroll-container">
      <div style="height: 1000px">
        <p v-for="i in 50" :key="i">内容 {{ i }}</p>
      </div>
    </a-scrollbar>
  </a-space>
</template>

<script setup lang="ts">
const scrollbarRef = ref()

const scrollToTop = () => {
  scrollbarRef.value?.scrollTop(0)
}

const scrollToBottom = () => {
  scrollbarRef.value?.scrollTop(1000)
}
</script>
```

## 最佳实践

### 1. 侧边栏菜单

```vue
<template>
  <div class="sidebar">
    <div class="sidebar-header">
      <h3>菜单</h3>
    </div>
    
    <a-scrollbar class="sidebar-menu" outer-class="sidebar-menu-outer">
      <a-menu>
        <a-menu-item v-for="item in menuItems" :key="item.key">
          <template #icon><i :class="item.icon" /></template>
          {{ item.title }}
        </a-menu-item>
      </a-menu>
    </a-scrollbar>
  </div>
</template>

<script setup lang="ts">
const menuItems = ref(
  Array.from({ length: 30 }, (_, i) => ({
    key: `menu-${i}`,
    title: `菜单项 ${i + 1}`,
    icon: 'icon-park-outline:folder'
  }))
)
</script>

<style scoped>
.sidebar {
  width: 240px;
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #fff;
}

.sidebar-header {
  padding: 16px;
  border-bottom: 1px solid var(--color-border);
}

.sidebar-menu-outer {
  flex: 1;
  overflow: hidden;
}
</style>
```

### 2. 聊天消息列表

```vue
<template>
  <div class="chat-container">
    <a-scrollbar ref="scrollbarRef" class="message-list">
      <div class="message" v-for="msg in messages" :key="msg.id">
        <div :class="['message-bubble', msg.type]">
          {{ msg.content }}
        </div>
      </div>
    </a-scrollbar>
    
    <div class="input-area">
      <a-input v-model="inputText" placeholder="输入消息" @press-enter="sendMessage" />
    </div>
  </div>
</template>

<script setup lang="ts">
const scrollbarRef = ref()
const inputText = ref('')
const messages = ref([
  { id: 1, type: 'received', content: '你好！' },
  { id: 2, type: 'sent', content: '你好，有什么可以帮助你的？' },
  { id: 3, type: 'received', content: '我想咨询一下产品问题' }
])

const sendMessage = () => {
  if (!inputText.value.trim()) return
  
  messages.value.push({
    id: Date.now(),
    type: 'sent',
    content: inputText.value
  })
  
  inputText.value = ''
  
  nextTick(() => {
    scrollbarRef.value?.scrollTop(10000)
  })
}
</script>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: 500px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
}

.message-list {
  flex: 1;
  padding: 16px;
}

.message {
  margin-bottom: 12px;
}

.message-bubble {
  max-width: 70%;
  padding: 8px 12px;
  border-radius: 8px;
}

.message-bubble.sent {
  margin-left: auto;
  background: var(--color-primary);
  color: white;
}

.message-bubble.received {
  background: var(--color-fill-2);
}

.input-area {
  padding: 12px;
  border-top: 1px solid var(--color-border);
}
</style>
```

### 3. 虚拟列表容器

```vue
<template>
  <div class="virtual-list-page">
    <a-scrollbar class="list-container">
      <a-list :bordered="false">
        <a-list-item v-for="item in items" :key="item.id">
          <a-list-item-meta :title="item.title" :description="item.desc" />
        </a-list-item>
      </a-list>
    </a-scrollbar>
  </div>
</template>

<script setup lang="ts">
const items = ref(
  Array.from({ length: 100 }, (_, i) => ({
    id: i + 1,
    title: `项目 ${i + 1}`,
    desc: `这是项目 ${i + 1} 的描述`
  }))
)
</script>

<style scoped>
.virtual-list-page {
  height: 400px;
}

.list-container {
  height: 100%;
}
</style>
```

### 4. 表格容器

```vue
<template>
  <div class="table-page">
    <a-scrollbar class="table-container">
      <a-table :data="tableData" :pagination="false">
        <template #columns>
          <a-table-column title="ID" data-index="id" />
          <a-table-column title="名称" data-index="name" />
          <a-table-column title="状态" data-index="status" />
        </template>
      </a-table>
    </a-scrollbar>
  </div>
</template>

<script setup lang="ts">
const tableData = ref(
  Array.from({ length: 50 }, (_, i) => ({
    id: i + 1,
    name: `项目 ${i + 1}`,
    status: i % 2 === 0 ? '启用' : '禁用'
  }))
)
</script>

<style scoped>
.table-page {
  height: 400px;
}

.table-container {
  height: 100%;
}
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| type | 滚动条类型 | `'embed' \| 'track'` | `'embed'` |
| hide | 隐藏滚动条 | `boolean` | `false` |
| disable-horizontal | 禁用横向滚动 | `boolean` | `false` |
| disable-vertical | 禁用纵向滚动 | `boolean` | `false` |
| outer-class | 外层容器类名 | `string \| array \| object` | `-` |
| outer-style | 外层容器样式 | `StyleValue` | `-` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| scroll | 滚动时触发 | `ev: Event` |

### Methods

| 方法名 | 说明 | 参数 |
|--------|------|------|
| scrollTo | 滚动到指定位置 | `options?: number \| { left?, top? }, y?: number` |
| scrollTop | 设置垂直滚动位置 | `top: number` |
| scrollLeft | 设置水平滚动位置 | `left: number` |

## 相关资源

- [官方文档](https://arco.design/vue/component/scrollbar)
