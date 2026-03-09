# Result 结果页

用于展示一系列操作结果。

## 何时使用

- 用于反馈一系列操作任务的处理结果。
- 当有重要操作需告知用户处理结果，且反馈内容较为复杂时使用。

## 代码示例

### 基础用法

基础结果页。

```vue
<template>
  <a-result status="success" title="操作成功">
    <template #subtitle>这是对操作结果的描述</template>
    <template #extra>
      <a-button type="primary">返回首页</a-button>
    </template>
  </a-result>
</template>
```

### 不同状态

不同状态的结果页。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-result status="success" title="成功" />
    <a-result status="warning" title="警告" />
    <a-result status="403" title="403" />
    <a-result status="404" title="404" />
    <a-result status="500" title="500" />
    <a-result status="info" title="信息" />
    <a-result status="error" title="错误" />
  </a-space>
</template>
```

### 自定义图标

自定义图标。

```vue
<template>
  <a-result title="自定义图标">
    <template #icon>
      <i class="icon-park-outline:smile" style="font-size: 80px; color: #3370ff" />
    </template>
    <template #extra>
      <a-button type="primary">继续</a-button>
    </template>
  </a-result>
</template>
```

### 复杂示例

复杂的结果页。

```vue
<template>
  <a-result status="success" title="提交成功">
    <template #subtitle>
      提交结果页用于反馈一系列操作任务的处理结果，如果仅是简单操作，使用 Message 全局提示反馈即可。
    </template>
    <template #extra>
      <a-space>
        <a-button type="primary">返回首页</a-button>
        <a-button>再次购买</a-button>
      </a-space>
    </template>
    <a-descriptions :column="1" bordered>
      <a-descriptions-item label="付款金额">¥ 568.00</a-descriptions-item>
      <a-descriptions-item label="付款账户">test@example.com</a-descriptions-item>
      <a-descriptions-item label="交易单号">123456789</a-descriptions-item>
    </a-descriptions>
  </a-result>
</template>
```

### 处理中

处理中状态。

```vue
<template>
  <a-result title="正在处理中">
    <template #subtitle>
      <a-progress :percent="60" />
    </template>
    <template #extra>
      <a-button type="primary">返回首页</a-button>
    </template>
  </a-result>
</template>
```

## API

### Result Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 标题 | `string` | `-` |
| subtitle | 副标题 | `string` | `-` |
| status | 状态 | `'success' \| 'warning' \| 'info' \| 'error' \| '403' \| '404' \| '500'` | `'info'` |
| is-bg | 是否有背景色 | `boolean` | `false` |

### Result Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | - |
| title | 标题 | - |
| subtitle | 副标题 | - |
| extra | 额外内容 | - |
| default | 内容 | - |

## 最佳实践

### 1. 订单提交成功

```vue
<script setup lang="ts">
const order = $ref({
  orderId: 'ORD202301010001',
  amount: 568,
  paymentMethod: '支付宝',
  createTime: '2023-01-01 10:00:00',
})

function goHome() {
  console.log('返回首页')
}

function buyAgain() {
  console.log('再次购买')
}
</script>

<template>
  <a-result status="success" title="订单提交成功">
    <template #subtitle>
      订单号: {{ order.orderId }}
    </template>
    <template #extra>
      <a-space>
        <a-button type="primary" @click="goHome">返回首页</a-button>
        <a-button @click="buyAgain">再次购买</a-button>
      </a-space>
    </template>
    <a-descriptions :column="1" bordered class="mt-4">
      <a-descriptions-item label="订单号">{{ order.orderId }}</a-descriptions-item>
      <a-descriptions-item label="订单金额">¥ {{ order.amount }}</a-descriptions-item>
      <a-descriptions-item label="支付方式">{{ order.paymentMethod }}</a-descriptions-item>
      <a-descriptions-item label="创建时间">{{ order.createTime }}</a-descriptions-item>
    </a-descriptions>
  </a-result>
</template>
```

### 2. 404 页面

```vue
<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

function goHome() {
  router.push('/')
}

function goBack() {
  router.back()
}
</script>

<template>
  <a-result status="404" subtitle="抱歉，您访问的页面不存在">
    <template #extra>
      <a-space>
        <a-button type="primary" @click="goHome">返回首页</a-button>
        <a-button @click="goBack">返回上一页</a-button>
      </a-space>
    </template>
  </a-result>
</template>
```

### 3. 403 页面

```vue
<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

function goHome() {
  router.push('/')
}
</script>

<template>
  <a-result status="403" subtitle="抱歉，您没有权限访问此页面">
    <template #extra>
      <a-button type="primary" @click="goHome">返回首页</a-button>
    </template>
  </a-result>
</template>
```

### 4. 错误页面

```vue
<script setup lang="ts">
function retry() {
  console.log('重试')
}

function goHome() {
  console.log('返回首页')
}
</script>

<template>
  <a-result status="error" title="操作失败">
    <template #subtitle>
      很抱歉，操作过程中出现错误，请稍后重试
    </template>
    <template #extra>
      <a-space>
        <a-button type="primary" @click="retry">重试</a-button>
        <a-button @click="goHome">返回首页</a-button>
      </a-space>
    </template>
  </a-result>
</template>
```

### 5. 流程完成

```vue
<script setup lang="ts">
const steps = $ref([
  { title: '提交申请', status: 'finish' },
  { title: '审核通过', status: 'finish' },
  { title: '开始执行', status: 'finish' },
  { title: '执行完成', status: 'finish' },
])

function viewDetails() {
  console.log('查看详情')
}
</script>

<template>
  <a-result status="success" title="流程执行完成">
    <template #subtitle>
      您的申请已处理完成
    </template>
    <template #extra>
      <a-button type="primary" @click="viewDetails">查看详情</a-button>
    </template>
    <a-steps :current="4" class="mt-4">
      <a-step
        v-for="step in steps"
        :key="step.title"
        :title="step.title"
        :status="step.status"
      />
    </a-steps>
  </a-result>
</template>
```

## 常见问题

### 1. 如何自定义图标？

```vue
<template>
  <a-result title="自定义图标">
    <template #icon>
      <i class="icon-park-outline:check-circle" style="font-size: 80px; color: #00b42a" />
    </template>
  </a-result>
</template>
```

### 2. 如何添加更多内容？

使用默认插槽：

```vue
<template>
  <a-result status="success" title="操作成功">
    <a-descriptions :column="1">
      <a-descriptions-item label="订单号">123456</a-descriptions-item>
      <a-descriptions-item label="金额">¥ 100</a-descriptions-item>
    </a-descriptions>
  </a-result>
</template>
```

### 3. 如何实现倒计时跳转？

```vue
<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()
const countdown = $ref(5)

onMounted(() => {
  const timer = setInterval(() => {
    countdown.value--
    if (countdown.value === 0) {
      clearInterval(timer)
      router.push('/')
    }
  }, 1000)
})
</script>

<template>
  <a-result status="success" title="操作成功">
    <template #subtitle>
      {{ countdown }} 秒后自动跳转到首页
    </template>
  </a-result>
</template>
```

## 与其他组件的配合

### 配合描述列表使用

```vue
<script setup lang="ts">
const order = $ref({
  orderId: 'ORD001',
  amount: 568,
  status: '已支付',
})
</script>

<template>
  <a-result status="success" title="订单提交成功">
    <a-descriptions :column="1" bordered>
      <a-descriptions-item label="订单号">{{ order.orderId }}</a-descriptions-item>
      <a-descriptions-item label="金额">¥ {{ order.amount }}</a-descriptions-item>
      <a-descriptions-item label="状态">{{ order.status }}</a-descriptions-item>
    </a-descriptions>
    <template #extra>
      <a-button type="primary">返回首页</a-button>
    </template>
  </a-result>
</template>
```

### 配合步骤条使用

```vue
<script setup lang="ts">
const steps = $ref([
  { title: '提交' },
  { title: '审核' },
  { title: '执行' },
  { title: '完成' },
])
</script>

<template>
  <a-result status="success" title="流程完成">
    <a-steps :current="4">
      <a-step v-for="step in steps" :key="step.title" :title="step.title" />
    </a-steps>
    <template #extra>
      <a-button type="primary">返回首页</a-button>
    </template>
  </a-result>
</template>
```

### 配合按钮使用

```vue
<template>
  <a-result status="success" title="操作成功">
    <template #extra>
      <a-space direction="vertical">
        <a-button type="primary" long>返回首页</a-button>
        <a-button long>再次操作</a-button>
      </a-space>
    </template>
  </a-result>
</template>
```
