# Badge 徽标

出现在图标或文字右上角的红色圆点、数字或者文字，表示有新内容或者待处理的信息。

## 何时使用

- 适用于产品化的 web 网站。
- 通知图标或者头像处显示未读消息数量。

## 代码示例

### 基础用法

基础用法。

```vue
<template>
  <a-space :size="40">
    <a-badge :count="5">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="5" :max-count="99">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="100" :max-count="99">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="1000" :max-count="999">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
  </a-space>
</template>
```

### 小红点

没有数字的红点。

```vue
<template>
  <a-space :size="40">
    <a-badge dot>
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge dot :count="10">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
  </a-space>
</template>
```

### 独立展示

独立展示数字或小红点。

```vue
<template>
  <a-space :size="40">
    <a-badge :count="5" />
    <a-badge :count="10" :max-count="9" />
    <a-badge :count="99" :max-count="99" />
    <a-badge :count="100" :max-count="99" />
    <a-badge dot />
  </a-space>
</template>
```

### 文本

文字徽标。

```vue
<template>
  <a-space :size="40">
    <a-badge text="新">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge text="热门">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
  </a-space>
</template>
```

### 状态点

状态点。

```vue
<template>
  <a-space direction="vertical" :size="10">
    <a-badge status="success" text="成功" />
    <a-badge status="processing" text="处理中" />
    <a-badge status="warning" text="警告" />
    <a-badge status="error" text="错误" />
    <a-badge status="default" text="默认" />
  </a-space>
</template>
```

### 自定义样式

自定义徽标样式。

```vue
<template>
  <a-space :size="40">
    <a-badge :count="5" :dot-style="{ background: 'rgb(var(--success-6))' }">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="5" :dot-style="{ background: 'rgb(var(--warning-6))' }">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="5" :dot-style="{ background: '#00b42a' }">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
  </a-space>
</template>
```

### 数字动画

数字变化动画。

```vue
<script setup lang="ts">
let count = $ref(5)

function increase() {
  count = Math.min(count + 1, 99)
}

function decrease() {
  count = Math.max(count - 1, 0)
}
</script>

<template>
  <a-space :size="40">
    <a-badge :count="count">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-button-group>
      <a-button @click="decrease">
        <i class="icon-park-outline:minus" />
      </a-button>
      <a-button @click="increase">
        <i class="icon-park-outline:plus" />
      </a-button>
    </a-button-group>
  </a-space>
</template>
```

### 偏移

设置徽标偏移位置。

```vue
<template>
  <a-space :size="40">
    <a-badge :count="5" :offset="[10, 10]">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="5" :offset="[-10, 10]">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge :count="5" :offset="[10, -10]">
      <a-avatar shape="square">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
  </a-space>
</template>
```

## API

### Badge Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| count | 展示的数字 | `number` | `0` |
| text | 自定义文本内容 | `string` | `-` |
| dot | 是否显示为小红点 | `boolean` | `false` |
| max-count | 展示封顶的数字值 | `number` | `99` |
| offset | 设置状态点的位置偏移 | `[number, number]` | `-` |
| status | 设置 Badge 为状态点 | `'default' \| 'success' \| 'processing' \| 'warning' \| 'error'` | `-` |
| dot-style | 自定义小圆点的样式 | `CSSProperties` | `-` |
| dot-class | 自定义小圆点的类名 | `string \| array \| object` | `-` |

### Badge Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| default | 要添加徽标的内容 | - |

## 最佳实践

### 1. 消息通知

```vue
<script setup lang="ts">
const notifications = $ref([
  { id: 1, type: 'message', count: 5 },
  { id: 2, type: 'notification', count: 12 },
  { id: 3, type: 'task', count: 3 },
])
</script>

<template>
  <a-space :size="24">
    <a-badge v-for="item in notifications" :key="item.id" :count="item.count">
      <a-button type="text">
        <template #icon>
          <i v-if="item.type === 'message'" class="icon-park-outline:message" />
          <i v-else-if="item.type === 'notification'" class="icon-park-outline:bell" />
          <i v-else class="icon-park-outline:check-one" />
        </template>
      </a-button>
    </a-badge>
  </a-space>
</template>
```

### 2. 购物车

```vue
<script setup lang="ts">
const cartCount = $ref(3)
</script>

<template>
  <a-badge :count="cartCount" :offset="[-5, 5]">
    <a-button type="primary">
      <template #icon><i class="icon-park-outline:shopping-cart" /></template>
      购物车
    </a-button>
  </a-badge>
</template>
```

### 3. 用户状态

```vue
<script setup lang="ts">
const users = $ref([
  { id: 1, name: '张三', status: 'success' },
  { id: 2, name: '李四', status: 'error' },
  { id: 3, name: '王五', status: 'processing' },
])
</script>

<template>
  <a-space direction="vertical">
    <div v-for="user in users" :key="user.id" class="flex items-center gap-2">
      <a-badge :status="user.status" />
      <span>{{ user.name }}</span>
    </div>
  </a-space>
</template>
```

### 4. 列表项徽标

```vue
<script setup lang="ts">
const items = $ref([
  { id: 1, title: '已完成', badge: 'success' },
  { id: 2, title: '待处理', badge: 'warning' },
  { id: 3, title: '已取消', badge: 'default' },
])
</script>

<template>
  <a-list>
    <a-list-item v-for="item in items" :key="item.id">
      <a-space>
        <a-badge :status="item.badge" />
        {{ item.title }}
      </a-space>
    </a-list-item>
  </a-list>
</template>
```

## 常见问题

### 1. 如何隐藏数字为 0 的徽标？

```vue
<script setup lang="ts">
const count = $ref(0)
</script>

<template>
  <!-- 使用 v-if 控制显示 -->
  <a-badge v-if="count > 0" :count="count">
    <a-avatar shape="square">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-badge>
  <a-avatar v-else shape="square">
    <i class="icon-park-outline:user" />
  </a-avatar>
  
  <!-- 或者使用计算属性 -->
  <a-badge :count="count" :hidden="count === 0">
    <a-avatar shape="square">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-badge>
</template>
```

### 2. 如何自定义徽标内容？

```vue
<template>
  <a-badge>
    <template #count>
      <span class="custom-badge">自定义</span>
    </template>
    <a-avatar shape="square">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-badge>
</template>

<style scoped>
.custom-badge {
  display: inline-block;
  padding: 0 6px;
  font-size: 12px;
  line-height: 18px;
  background: rgb(var(--primary-6));
  color: #fff;
  border-radius: 9px;
}
</style>
```

### 3. 如何设置徽标的位置？

```vue
<template>
  <!-- 向右偏移 10px，向下偏移 10px -->
  <a-badge :count="5" :offset="[10, 10]">
    <a-avatar shape="square">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-badge>
  
  <!-- 向左偏移 10px，向上偏移 10px -->
  <a-badge :count="5" :offset="[-10, -10]">
    <a-avatar shape="square">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-badge>
</template>
```

### 4. 如何实现数字动画？

```vue
<script setup lang="ts">
let count = $ref(0)

function animateCount() {
  const target = 10
  const duration = 1000
  const step = target / (duration / 16)
  
  const timer = setInterval(() => {
    count += step
    if (count >= target) {
      count = target
      clearInterval(timer)
    }
  }, 16)
}
</script>

<template>
  <a-badge :count="Math.round(count)">
    <a-button @click="animateCount">开始动画</a-button>
  </a-badge>
</template>
```

## 与其他组件的配合

### 配合导航菜单使用

```vue
<template>
  <a-menu mode="horizontal">
    <a-menu-item key="1">
      <a-badge :count="5" :offset="[10, -5]">
        <span>消息</span>
      </a-badge>
    </a-menu-item>
    <a-menu-item key="2">
      <a-badge :count="12" :offset="[10, -5]">
        <span>通知</span>
      </a-badge>
    </a-menu-item>
    <a-menu-item key="3">首页</a-menu-item>
  </a-menu>
</template>
```

### 配合头像使用

```vue
<script setup lang="ts">
const users = $ref([
  { id: 1, name: '张三', online: true },
  { id: 2, name: '李四', online: false },
])
</script>

<template>
  <a-space>
    <a-badge
      v-for="user in users"
      :key="user.id"
      :dot="true"
      :dot-style="{
        background: user.online ? '#00b42a' : '#c9cdd4',
      }"
      :offset="[-5, 25]"
    >
      <a-avatar>{{ user.name[0] }}</a-avatar>
    </a-badge>
  </a-space>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const tasks = $ref([
  { id: 1, title: '待处理任务', count: 5, status: 'warning' },
  { id: 2, title: '已完成任务', count: 12, status: 'success' },
  { id: 3, title: '已取消任务', count: 3, status: 'default' },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="task in tasks" :key="task.id" :span="8">
      <a-card>
        <a-space direction="vertical" fill>
          <div class="flex items-center justify-between">
            <span>{{ task.title }}</span>
            <a-badge :status="task.status" />
          </div>
          <div class="text-2xl font-bold">{{ task.count }}</div>
        </a-space>
      </a-card>
    </a-col>
  </a-row>
</template>
```

### 配合 Tab 使用

```vue
<script setup lang="ts">
let activeKey = $ref('1')

const tabs = $ref([
  { key: '1', title: '全部', count: 0 },
  { key: '2', title: '未读', count: 5 },
  { key: '3', title: '已读', count: 12 },
])
</script>

<template>
  <a-tabs v-model:active-key="activeKey">
    <a-tab-pane v-for="tab in tabs" :key="tab.key">
      <template #title>
        <a-badge
          v-if="tab.count > 0"
          :count="tab.count"
          :dot-style="{ background: 'rgb(var(--primary-6))' }"
        >
          {{ tab.title }}
        </a-badge>
        <span v-else>{{ tab.title }}</span>
      </template>
      {{ tab.title }}内容
    </a-tab-pane>
  </a-tabs>
</template>
```
