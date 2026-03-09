# Timeline 时间轴

垂直展示时间流信息。

## 何时使用

- 当有一系列信息需要按时间排列时，可以使用时间轴。
- 当需要展示某个流程的进度时，可以使用时间轴。

## 代码示例

### 基础用法

基础时间轴。

```vue
<template>
  <a-timeline>
    <a-timeline-item label="2023-01-01">创建项目</a-timeline-item>
    <a-timeline-item label="2023-01-02">开始开发</a-timeline-item>
    <a-timeline-item label="2023-01-03">项目完成</a-timeline-item>
  </a-timeline>
</template>
```

### 自定义节点

自定义时间轴节点。

```vue
<template>
  <a-timeline>
    <a-timeline-item label="2023-01-01">
      <template #dot>
        <i class="icon-park-outline:check" style="color: #00b42a" />
      </template>
      创建项目
    </a-timeline-item>
    <a-timeline-item label="2023-01-02">
      <template #dot>
        <i class="icon-park-outline:check" style="color: #00b42a" />
      </template>
      开始开发
    </a-timeline-item>
    <a-timeline-item label="2023-01-03">
      <template #dot>
        <i class="icon-park-outline:close" style="color: #f53f3f" />
      </template>
      项目完成
    </a-timeline-item>
  </a-timeline>
</template>
```

### 自定义时间轴点颜色

自定义时间轴点颜色。

```vue
<template>
  <a-timeline>
    <a-timeline-item label="2023-01-01" dot-color="#00b42a">绿色</a-timeline-item>
    <a-timeline-item label="2023-01-02" dot-color="#ff7d00">橙色</a-timeline-item>
    <a-timeline-item label="2023-01-03" dot-color="#f53f3f">红色</a-timeline-item>
  </a-timeline>
</template>
```

### 左侧时间轴点

时间轴点在左侧。

```vue
<template>
  <a-timeline mode="left">
    <a-timeline-item label="2023-01-01">创建项目</a-timeline-item>
    <a-timeline-item label="2023-01-02">开始开发</a-timeline-item>
    <a-timeline-item label="2023-01-03">项目完成</a-timeline-item>
  </a-timeline>
</template>
```

### 交替展现

交替展现时间轴。

```vue
<template>
  <a-timeline mode="alternate">
    <a-timeline-item label="2023-01-01">创建项目</a-timeline-item>
    <a-timeline-item label="2023-01-02">开始开发</a-timeline-item>
    <a-timeline-item label="2023-01-03">项目完成</a-timeline-item>
  </a-timeline>
</template>
```

### 标签位置

标签位置。

```vue
<template>
  <a-timeline label-position="relative">
    <a-timeline-item label="2023-01-01">创建项目</a-timeline-item>
    <a-timeline-item label="2023-01-02">开始开发</a-timeline-item>
    <a-timeline-item label="2023-01-03">项目完成</a-timeline-item>
  </a-timeline>
</template>
```

## API

### Timeline Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| reverse | 是否倒序 | `boolean` | `false` |
| mode | 时间轴展示模式 | `'left' \| 'right' \| 'alternate'` | `'right'` |
| label-position | 标签位置 | `'same' \| 'relative'` | `'same'` |

### TimelineItem Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| label | 标签 | `string` | `-` |
| dot-color | 节点颜色 | `string` | `-` |
| line-type | 线条类型 | `'solid' \| 'dashed' \| 'dotted'` | `'solid'` |
| line-color | 线条颜色 | `string` | `-` |
| label-position | 标签位置 | `'same' \| 'relative'` | `-` |

### TimelineItem Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| dot | 节点 | - |
| label | 标签 | - |
| default | 内容 | - |

## 最佳实践

### 1. 审批流程

```vue
<script setup lang="ts">
const timeline = $ref([
  { label: '2023-01-01 09:00', content: '提交申请', status: 'success' },
  { label: '2023-01-01 10:00', content: '主管审批', status: 'success' },
  { label: '2023-01-01 14:00', content: '经理审批', status: 'process' },
  { label: '待定', content: '审批完成', status: 'wait' },
])

function getStatusColor(status: string) {
  switch (status) {
    case 'success': return '#00b42a'
    case 'process': return '#3370ff'
    case 'wait': return '#c9cdd4'
    default: return '#c9cdd4'
  }
}
</script>

<template>
  <a-timeline>
    <a-timeline-item
      v-for="item in timeline"
      :key="item.label"
      :label="item.label"
      :dot-color="getStatusColor(item.status)"
    >
      {{ item.content }}
    </a-timeline-item>
  </a-timeline>
</template>
```

### 2. 订单跟踪

```vue
<script setup lang="ts">
const timeline = $ref([
  { time: '2023-01-01 10:00', content: '订单已提交', location: '北京' },
  { time: '2023-01-01 14:00', content: '订单已支付', location: '北京' },
  { time: '2023-01-02 09:00', content: '商品已发货', location: '北京仓库' },
  { time: '2023-01-03 10:00', content: '商品已送达', location: '上海' },
])
</script>

<template>
  <a-timeline label-position="relative">
    <a-timeline-item
      v-for="item in timeline"
      :key="item.time"
      :label="item.time"
    >
      <div class="font-medium">{{ item.content }}</div>
      <div class="text-sm text-gray-500">{{ item.location }}</div>
    </a-timeline-item>
  </a-timeline>
</template>
```

### 3. 项目进度

```vue
<script setup lang="ts">
const timeline = $ref([
  { label: '第一阶段', content: '需求分析', status: 'success', icon: 'check' },
  { label: '第二阶段', content: '设计阶段', status: 'success', icon: 'check' },
  { label: '第三阶段', content: '开发阶段', status: 'process', icon: 'loading' },
  { label: '第四阶段', content: '测试阶段', status: 'wait', icon: 'time' },
  { label: '第五阶段', content: '上线部署', status: 'wait', icon: 'time' },
])

function getIconColor(status: string) {
  switch (status) {
    case 'success': return '#00b42a'
    case 'process': return '#3370ff'
    default: return '#c9cdd4'
  }
}
</script>

<template>
  <a-timeline>
    <a-timeline-item
      v-for="item in timeline"
      :key="item.label"
      :label="item.label"
      :dot-color="getIconColor(item.status)"
    >
      <template #dot>
        <i :class="`icon-park-outline:${item.icon}`" :style="{ color: getIconColor(item.status) }" />
      </template>
      {{ item.content }}
    </a-timeline-item>
  </a-timeline>
</template>
```

## 常见问题

### 1. 如何倒序展示？

```vue
<template>
  <a-timeline reverse>
    <a-timeline-item label="2023-01-01">事件 1</a-timeline-item>
    <a-timeline-item label="2023-01-02">事件 2</a-timeline-item>
  </a-timeline>
</template>
```

### 2. 如何隐藏时间轴线？

使用 CSS：

```vue
<template>
  <a-timeline class="no-line">
    <a-timeline-item label="2023-01-01">事件 1</a-timeline-item>
  </a-timeline>
</template>

<style scoped>
.no-line :deep(.arco-timeline-item-content::before) {
  display: none;
}
</style>
```

### 3. 如何自定义节点大小？

```vue
<template>
  <a-timeline>
    <a-timeline-item label="2023-01-01">
      <template #dot>
        <div style="width: 16px; height: 16px; background: #3370ff; border-radius: 50%;" />
      </template>
      自定义节点
    </a-timeline-item>
  </a-timeline>
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const timeline = $ref([
  { label: '2023-01-01', content: '创建项目' },
  { label: '2023-01-02', content: '开始开发' },
])
</script>

<template>
  <a-card title="项目进度">
    <a-timeline>
      <a-timeline-item
        v-for="item in timeline"
        :key="item.label"
        :label="item.label"
      >
        {{ item.content }}
      </a-timeline-item>
    </a-timeline>
  </a-card>
</template>
```

### 配合描述列表使用

```vue
<script setup lang="ts">
const order = $ref({
  orderId: 'ORD001',
  status: '已发货',
  timeline: [
    { time: '2023-01-01 10:00', content: '订单提交' },
    { time: '2023-01-01 14:00', content: '支付成功' },
    { time: '2023-01-02 09:00', content: '商品发货' },
  ],
})
</script>

<template>
  <a-space direction="vertical" fill>
    <a-descriptions :column="2" bordered>
      <a-descriptions-item label="订单号">{{ order.orderId }}</a-descriptions-item>
      <a-descriptions-item label="状态">{{ order.status }}</a-descriptions-item>
    </a-descriptions>
    
    <a-card title="订单跟踪">
      <a-timeline>
        <a-timeline-item
          v-for="item in order.timeline"
          :key="item.time"
          :label="item.time"
        >
          {{ item.content }}
        </a-timeline-item>
      </a-timeline>
    </a-card>
  </a-space>
</template>
```
