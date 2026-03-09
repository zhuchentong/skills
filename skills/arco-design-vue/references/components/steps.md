# Steps 步骤条

引导用户按流程完成任务的导航条。

## 何时使用

- 当任务复杂或者存在先后关系时，将其分解成一系列步骤，从而简化任务。

## 代码示例

### 基础用法

基础步骤条。

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-space direction="vertical" fill>
    <a-steps :current="current">
      <a-step title="步骤 1" description="这是步骤 1 的描述" />
      <a-step title="步骤 2" description="这是步骤 2 的描述" />
      <a-step title="步骤 3" description="这是步骤 3 的描述" />
    </a-steps>
    <a-space>
      <a-button @click="current = Math.max(0, current - 1)">上一步</a-button>
      <a-button type="primary" @click="current = Math.min(2, current + 1)">下一步</a-button>
    </a-space>
  </a-space>
</template>
```

### 小型步骤条

小型步骤条。

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-steps :current="current" size="small">
    <a-step title="步骤 1" />
    <a-step title="步骤 2" />
    <a-step title="步骤 3" />
  </a-steps>
</template>
```

### 垂直步骤条

垂直方向的步骤条。

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-steps :current="current" direction="vertical">
    <a-step title="步骤 1" description="这是步骤 1 的描述" />
    <a-step title="步骤 2" description="这是步骤 2 的描述" />
    <a-step title="步骤 3" description="这是步骤 3 的描述" />
  </a-steps>
</template>
```

### 图标

自定义图标。

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-steps :current="current">
    <a-step title="登录">
      <template #icon><i class="icon-park-outline:user" /></template>
    </a-step>
    <a-step title="验证">
      <template #icon><i class="icon-park-outline:shield" /></template>
    </a-step>
    <a-step title="完成">
      <template #icon><i class="icon-park-outline:check" /></template>
    </a-step>
  </a-steps>
</template>
```

### 步骤状态

步骤的运行状态。

```vue
<template>
  <a-steps>
    <a-step title="步骤 1" status="process" />
    <a-step title="步骤 2" status="wait" />
    <a-step title="步骤 3" status="wait" />
  </a-steps>
</template>
```

### 点状步骤条

点状步骤条。

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-steps :current="current" type="dot">
    <a-step title="步骤 1" description="这是步骤 1 的描述" />
    <a-step title="步骤 2" description="这是步骤 2 的描述" />
    <a-step title="步骤 3" description="这是步骤 3 的描述" />
  </a-steps>
</template>
```

### 可点击

可点击切换步骤。

```vue
<script setup lang="ts">
const current = $ref(1)

function handleChange(newCurrent: number) {
  current = newCurrent
}
</script>

<template>
  <a-steps :current="current" @change="handleChange">
    <a-step title="步骤 1" description="这是步骤 1 的描述" />
    <a-step title="步骤 2" description="这是步骤 2 的描述" />
    <a-step title="步骤 3" description="这是步骤 3 的描述" />
  </a-steps>
</template>
```

### 子标题

带子标题的步骤条。

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-steps :current="current">
    <a-step title="步骤 1">
      <template #subtitle>2023-01-01</template>
      <template #description>这是步骤 1 的描述</template>
    </a-step>
    <a-step title="步骤 2">
      <template #subtitle>2023-01-02</template>
      <template #description>这是步骤 2 的描述</template>
    </a-step>
    <a-step title="步骤 3">
      <template #subtitle>2023-01-03</template>
      <template #description>这是步骤 3 的描述</template>
    </a-step>
  </a-steps>
</template>
```

## API

### Steps Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| current / v-model:current | 当前步骤 | `number` | `1` |
| type | 类型 | `'default' \| 'dot' \| 'navigation'` | `'default'` |
| size | 尺寸 | `'small' \| 'default'` | `'default'` |
| direction | 方向 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| label-placement | 标签放置位置 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| changeable | 是否可以点击切换 | `boolean` | `false` |
| line-less | 是否是无连接线风格 | `boolean` | `false` |

### Step Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 标题 | `string` | `-` |
| description | 描述 | `string` | `-` |
| status | 状态 | `'wait' \| 'process' \| 'finish' \| 'error'` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |

### Steps Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 点击切换步骤时触发 | current: `number` |

### Step Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | step: `number` |
| title | 标题 | - |
| description | 描述 | - |
| subtitle | 子标题 | - |

## 最佳实践

### 1. 表单分步

```vue
<script setup lang="ts">
const current = $ref(1)

const form = $ref({
  // 步骤 1：基本信息
  name: '',
  email: '',
  // 步骤 2：详细信息
  phone: '',
  address: '',
  // 步骤 3：确认
  agreed: false,
})

function handleNext() {
  if (current.value < 3) {
    current.value++
  }
}

function handlePrev() {
  if (current.value > 1) {
    current.value--
  }
}

function handleSubmit() {
  Message.success('提交成功')
}
</script>

<template>
  <a-space direction="vertical" fill>
    <a-steps :current="current">
      <a-step title="基本信息" />
      <a-step title="详细信息" />
      <a-step title="确认提交" />
    </a-steps>
    
    <a-card>
      <!-- 步骤 1 -->
      <a-form v-if="current === 1" :model="form">
        <a-form-item label="姓名">
          <a-input v-model="form.name" />
        </a-form-item>
        <a-form-item label="邮箱">
          <a-input v-model="form.email" />
        </a-form-item>
      </a-form>
      
      <!-- 步骤 2 -->
      <a-form v-if="current === 2" :model="form">
        <a-form-item label="电话">
          <a-input v-model="form.phone" />
        </a-form-item>
        <a-form-item label="地址">
          <a-input v-model="form.address" />
        </a-form-item>
      </a-form>
      
      <!-- 步骤 3 -->
      <div v-if="current === 3">
        <a-descriptions :column="1" bordered>
          <a-descriptions-item label="姓名">{{ form.name }}</a-descriptions-item>
          <a-descriptions-item label="邮箱">{{ form.email }}</a-descriptions-item>
          <a-descriptions-item label="电话">{{ form.phone }}</a-descriptions-item>
          <a-descriptions-item label="地址">{{ form.address }}</a-descriptions-item>
        </a-descriptions>
        <a-checkbox v-model="form.agreed" class="mt-4">
          我确认以上信息无误
        </a-checkbox>
      </div>
    </a-card>
    
    <a-space>
      <a-button
        v-if="current > 1"
        @click="handlePrev"
      >
        上一步
      </a-button>
      <a-button
        v-if="current < 3"
        type="primary"
        @click="handleNext"
      >
        下一步
      </a-button>
      <a-button
        v-if="current === 3"
        type="primary"
        :disabled="!form.agreed"
        @click="handleSubmit"
      >
        提交
      </a-button>
    </a-space>
  </a-space>
</template>
```

### 2. 订单流程

```vue
<script setup lang="ts">
const orderStatus = $ref({
  current: 3,
  steps: [
    { title: '提交订单', time: '2023-01-01 10:00' },
    { title: '支付成功', time: '2023-01-01 10:05' },
    { title: '商品发货', time: '2023-01-02 09:00' },
    { title: '确认收货', time: '' },
    { title: '订单完成', time: '' },
  ],
})
</script>

<template>
  <a-steps :current="orderStatus.current">
    <a-step
      v-for="(step, index) in orderStatus.steps"
      :key="index"
      :title="step.title"
    >
      <template #subtitle>{{ step.time }}</template>
    </a-step>
  </a-steps>
</template>
```

### 3. 垂直流程

```vue
<script setup lang="ts">
const process = $ref([
  { title: '开始', description: '流程开始', status: 'finish' },
  { title: '审核', description: '等待审核', status: 'process' },
  { title: '执行', description: '执行中', status: 'wait' },
  { title: '完成', description: '流程完成', status: 'wait' },
])
</script>

<template>
  <a-steps direction="vertical">
    <a-step
      v-for="(item, index) in process"
      :key="index"
      :title="item.title"
      :description="item.description"
      :status="item.status"
    />
  </a-steps>
</template>
```

## 常见问题

### 1. 如何控制步骤的切换？

使用 `v-model:current` 或 `current` 属性：

```vue
<script setup lang="ts">
const current = $ref(1)

function next() {
  current.value++
}

function prev() {
  current.value--
}
</script>

<template>
  <a-steps v-model:current="current">
    <a-step title="步骤 1" />
    <a-step title="步骤 2" />
    <a-step title="步骤 3" />
  </a-steps>
</template>
```

### 2. 如何设置某个步骤为错误状态？

使用 `status` 属性：

```vue
<template>
  <a-steps :current="2">
    <a-step title="步骤 1" status="finish" />
    <a-step title="步骤 2" status="error" />
    <a-step title="步骤 3" status="wait" />
  </a-steps>
</template>
```

### 3. 如何隐藏连接线？

使用 `line-less` 属性：

```vue
<template>
  <a-steps line-less>
    <a-step title="步骤 1" />
    <a-step title="步骤 2" />
    <a-step title="步骤 3" />
  </a-steps>
</template>
```

### 4. 如何自定义已完成步骤的图标？

```vue
<script setup lang="ts">
const current = $ref(2)
</script>

<template>
  <a-steps :current="current">
    <a-step title="步骤 1">
      <template #icon="{ step }">
        <i v-if="step < current" class="icon-park-outline:check" />
        <span v-else>{{ step + 1 }}</span>
      </template>
    </a-step>
    <a-step title="步骤 2">
      <template #icon="{ step }">
        <i v-if="step < current" class="icon-park-outline:check" />
        <span v-else>{{ step + 1 }}</span>
      </template>
    </a-step>
    <a-step title="步骤 3">
      <template #icon="{ step }">
        <span>{{ step + 1 }}</span>
      </template>
    </a-step>
  </a-steps>
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const current = $ref(1)
</script>

<template>
  <a-card>
    <a-steps :current="current">
      <a-step title="步骤 1" />
      <a-step title="步骤 2" />
      <a-step title="步骤 3" />
    </a-steps>
    
    <div class="mt-4">
      <!-- 步骤内容 -->
    </div>
  </a-card>
</template>
```

### 配合表单使用

```vue
<script setup lang="ts">
const current = $ref(1)

const form = $ref({
  name: '',
  email: '',
})
</script>

<template>
  <a-space direction="vertical" fill>
    <a-steps :current="current">
      <a-step title="基本信息" />
      <a-step title="详细信息" />
    </a-steps>
    
    <a-form :model="form">
      <template v-if="current === 1">
        <a-form-item label="姓名">
          <a-input v-model="form.name" />
        </a-form-item>
      </template>
      
      <template v-if="current === 2">
        <a-form-item label="邮箱">
          <a-input v-model="form.email" />
        </a-form-item>
      </template>
    </a-form>
    
    <a-space>
      <a-button @click="current = 1">上一步</a-button>
      <a-button type="primary" @click="current = 2">下一步</a-button>
    </a-space>
  </a-space>
</template>
```

### 配合 Modal 使用

```vue
<script setup lang="ts">
let visible = $ref(false)
const current = $ref(1)
</script>

<template>
  <a-button @click="visible = true">打开向导</a-button>
  
  <a-modal v-model:visible="visible" title="向导">
    <a-steps :current="current" size="small">
      <a-step title="步骤 1" />
      <a-step title="步骤 2" />
      <a-step title="步骤 3" />
    </a-steps>
    
    <div class="mt-4">
      步骤 {{ current }} 的内容
    </div>
    
    <template #footer>
      <a-space>
        <a-button @click="current = Math.max(1, current - 1)">上一步</a-button>
        <a-button type="primary" @click="current = Math.min(3, current + 1)">下一步</a-button>
      </a-space>
    </template>
  </a-modal>
</template>
```
