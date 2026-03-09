# Statistic 数值显示

展示统计数值。

## 何时使用

- 当需要突出某个或某组数字时。
- 当需要展示带符号的数字时。
- 当需要展示用于展示某项指标时。

## 代码示例

### 基础用法

简单的数值展示。

```vue
<template>
  <a-space direction="vertical">
    <a-statistic title="用户数" :value="123456" />
    <a-statistic title="金额" :value="123456.78" :precision="2" />
  </a-space>
</template>
```

### 前缀和后缀

添加前缀和后缀。

```vue
<template>
  <a-space direction="vertical">
    <a-statistic title="余额" :value="123456.78" :precision="2">
      <template #prefix>¥</template>
    </a-statistic>
    <a-statistic title="增长率" :value="12.5" :precision="1">
      <template #suffix>%</template>
    </a-statistic>
  </a-space>
</template>
```

### 自定义数值样式

自定义数值样式。

```vue
<template>
  <a-statistic
    title="分数"
    :value="98"
    :value-style="{ color: '#00b42a', fontSize: '40px', fontWeight: 'bold' }"
  />
</template>
```

### 分组分割

千分位分割。

```vue
<template>
  <a-statistic title="用户数" :value="123456789" :group-separator="','" />
</template>
```

### 倒计时

倒计时。

```vue
<script setup lang="ts">
const deadline = Date.now() + 1000 * 60 * 60 * 24
</script>

<template>
  <a-statistic-countdown title="倒计时" :value="deadline" />
</template>
```

### 倒计时格式

自定义倒计时格式。

```vue
<script setup lang="ts">
const deadline = Date.now() + 1000 * 60 * 60 * 2
</script>

<template>
  <a-space direction="vertical">
    <a-statistic-countdown title="倒计时" :value="deadline" format="HH:mm:ss" />
    <a-statistic-countdown title="倒计时" :value="deadline" format="HH小时mm分钟ss秒" />
  </a-space>
</template>
```

### 卡片中使用

在卡片中使用。

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="6">
      <a-card>
        <a-statistic title="用户数" :value="123456" />
      </a-card>
    </a-col>
    <a-col :span="6">
      <a-card>
        <a-statistic title="收入" :value="123456.78" :precision="2">
          <template #prefix>¥</template>
        </a-statistic>
      </a-card>
    </a-col>
    <a-col :span="6">
      <a-card>
        <a-statistic title="增长率" :value="12.5" :precision="1">
          <template #suffix>%</template>
        </a-statistic>
      </a-card>
    </a-col>
  </a-row>
</template>
```

## API

### Statistic Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 数值的标题 | `string` | `-` |
| value | 数值内容 | `number` | `-` |
| precision | 数值精度 | `number` | `-` |
| prefix | 设置前置标签 | `string` | `-` |
| suffix | 设置后置标签 | `string` | `-` |
| value-style | 设置数值区域的样式 | `CSSProperties` | `-` |
| group-separator | 设置千分位标识符 | `string` | `-` |
| loading | 是否处于加载状态 | `boolean` | `false` |
| animation | 是否使用动画效果 | `boolean` | `false` |
| animation-duration | 动画持续时间 | `number` | `2000` |

### StatisticCountdown Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 数值的标题 | `string` | `-` |
| value | 截止时间 | `number` | `-` |
| format | 格式化倒计时展示 | `string` | `'HH:mm:ss'` |
| value-style | 设置数值区域的样式 | `CSSProperties` | `-` |
| now | 当前时间 | `number` | `Date.now()` |

### Statistic Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| finish | 倒计时完成时触发（Countdown 专用） | - |

### Statistic Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| title | 标题 | - |
| prefix | 前缀 | - |
| suffix | 后缀 | - |
| formatter | 格式化数值 | - |
| default | 内容 | - |

## 最佳实践

### 1. 数据面板

```vue
<script setup lang="ts">
const statistics = $ref([
  { title: '总用户', value: 123456, icon: 'user' },
  { title: '总收入', value: 1234567.89, prefix: '¥', precision: 2, icon: 'money' },
  { title: '订单数', value: 9876, icon: 'shopping-cart' },
  { title: '增长率', value: 12.5, suffix: '%', precision: 1, icon: 'chart-line' },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="stat in statistics" :key="stat.title" :span="6">
      <a-card>
        <a-statistic
          :title="stat.title"
          :value="stat.value"
          :precision="stat.precision"
          :group-separator="','"
        >
          <template v-if="stat.prefix" #prefix>{{ stat.prefix }}</template>
          <template v-if="stat.suffix" #suffix>{{ stat.suffix }}</template>
        </a-statistic>
      </a-card>
    </a-col>
  </a-row>
</template>
```

### 2. 带趋势的统计

```vue
<script setup lang="ts">
const data = $ref([
  { title: '本周销售额', value: 123456.78, trend: 12.5 },
  { title: '本月销售额', value: 567890.12, trend: -5.2 },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="item in data" :key="item.title" :span="12">
      <a-card>
        <a-statistic :title="item.title" :value="item.value" :precision="2">
          <template #prefix>¥</template>
          <template #suffix>
            <span :style="{ color: item.trend >= 0 ? '#00b42a' : '#f53f3f' }">
              <i :class="item.trend >= 0 ? 'icon-park-outline:arrow-up' : 'icon-park-outline:arrow-down'" />
              {{ Math.abs(item.trend) }}%
            </span>
          </template>
        </a-statistic>
      </a-card>
    </a-col>
  </a-row>
</template>
```

### 3. 实时数据

```vue
<script setup lang="ts">
const onlineUsers = $ref(1234)

onMounted(() => {
  setInterval(() => {
    onlineUsers.value = Math.floor(Math.random() * 10000)
  }, 3000)
})
</script>

<template>
  <a-card>
    <a-statistic title="在线用户" :value="onlineUsers" animation>
      <template #suffix>
        <span class="text-gray-500">人</span>
      </template>
    </a-statistic>
  </a-card>
</template>
```

### 4. 倒计时活动

```vue
<script setup lang="ts">
const deadline = Date.now() + 1000 * 60 * 60 * 24 * 3 // 3天后
</script>

<template>
  <a-card title="限时活动">
    <a-statistic-countdown
      title="距离结束还有"
      :value="deadline"
      format="D天HH小时mm分钟ss秒"
    />
    <template #extra>
      <a-button type="primary">立即参与</a-button>
    </template>
  </a-card>
</template>
```

## 常见问题

### 1. 如何格式化数值？

使用 `precision` 设置小数位数：

```vue
<template>
  <a-statistic :value="1234.5678" :precision="2" />
</template>
```

### 2. 如何添加千分位？

使用 `group-separator`：

```vue
<template>
  <a-statistic :value="123456789" group-separator="," />
</template>
```

### 3. 如何自定义数值显示？

使用插槽：

```vue
<template>
  <a-statistic :value="100">
    <template #formatter>
      <span class="text-red">满 100 分</span>
    </template>
  </a-statistic>
</template>
```

### 4. 如何暂停倒计时？

```vue
<script setup lang="ts">
let value = $ref(Date.now() + 1000 * 60)
let paused = $ref(false)
</script>

<template>
  <a-space direction="vertical">
    <a-statistic-countdown :value="value" :now="paused ? value - Date.now() : Date.now()" />
    <a-button @click="paused = !paused">{{ paused ? '继续' : '暂停' }}</a-button>
  </a-space>
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const statistics = $ref([
  { title: '用户数', value: 123456 },
  { title: '订单数', value: 9876 },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="stat in statistics" :key="stat.title" :span="12">
      <a-card>
        <a-statistic :title="stat.title" :value="stat.value" />
      </a-card>
    </a-col>
  </a-row>
</template>
```

### 配合进度条使用

```vue
<script setup lang="ts">
const data = $ref({
  total: 100,
  used: 75,
})
</script>

<template>
  <a-card>
    <a-space direction="vertical" fill style="width: 100%">
      <a-statistic title="已使用空间" :value="data.used">
        <template #suffix>/ {{ data.total }} GB</template>
      </a-statistic>
      <a-progress :percent="(data.used / data.total) * 100" />
    </a-space>
  </a-card>
</template>
```

### 配合描述列表使用

```vue
<script setup lang="ts">
const order = $ref({
  orderId: 'ORD001',
  amount: 1234.56,
  items: 5,
})
</script>

<template>
  <a-descriptions :column="3" bordered>
    <a-descriptions-item label="订单号">{{ order.orderId }}</a-descriptions-item>
    <a-descriptions-item label="商品数量">
      <a-statistic :value="order.items" />
    </a-descriptions-item>
    <a-descriptions-item label="订单金额">
      <a-statistic :value="order.amount" :precision="2">
        <template #prefix>¥</template>
      </a-statistic>
    </a-descriptions-item>
  </a-descriptions>
</template>
```
