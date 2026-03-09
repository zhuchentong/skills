# Progress 进度条

展示操作的当前进度。

## 何时使用

在操作需要较长时间才能完成时，为用户显示该操作的当前进度和状态。

## 代码示例

### 基础用法

标准的进度条。

```vue
<script setup lang="ts">
let percent = $ref(30)
</script>

<template>
  <a-space direction="vertical" fill>
    <a-progress :percent="percent" />
    <a-button @click="percent = Math.min(100, percent + 10)">增加</a-button>
    <a-button @click="percent = Math.max(0, percent - 10)">减少</a-button>
  </a-space>
</template>
```

### 状态

进度条的状态。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-progress :percent="30" />
    <a-progress :percent="70" status="warning" />
    <a-progress :percent="100" status="success" />
    <a-progress :percent="50" status="danger" />
  </a-space>
</template>
```

### 不显示信息

不显示文字信息和图标。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-progress :percent="30" :show-text="false" />
    <a-progress :percent="70" :show-text="false" />
  </a-space>
</template>
```

### 自定义文字

通过插槽自定义显示文字。

```vue
<template>
  <a-progress :percent="30">
    <template #text="percent">{{ percent }}%</template>
  </a-progress>
</template>
```

### 渐变色

使用渐变色显示进度。

```vue
<template>
  <a-progress
    :percent="percent"
    :color="{
      '0%': 'rgb(var(--primary-6))',
      '100%': 'rgb(var(--success-6))',
    }"
  />
</template>

<script setup lang="ts">
const percent = $ref(60)
</script>
```

### 扇形

扇形进度条。

```vue
<script setup lang="ts">
let percent = $ref(30)
</script>

<template>
  <a-space direction="vertical">
    <a-progress type="circle" :percent="percent" />
    <a-button @click="percent = Math.min(100, percent + 10)">增加</a-button>
  </a-space>
</template>
```

### 扇形状态

扇形进度条的状态。

```vue
<template>
  <a-space>
    <a-progress type="circle" :percent="30" />
    <a-progress type="circle" :percent="70" status="warning" />
    <a-progress type="circle" :percent="100" status="success" />
    <a-progress type="circle" :percent="50" status="danger" />
  </a-space>
</template>
```

### 扇形尺寸

不同尺寸的扇形进度条。

```vue
<template>
  <a-space align="center">
    <a-progress type="circle" :percent="30" :size="'mini'" />
    <a-progress type="circle" :percent="30" :size="'small'" />
    <a-progress type="circle" :percent="30" :size="'medium'" />
    <a-progress type="circle" :percent="30" :size="'large'" />
    <a-progress type="circle" :percent="30" :width="80" />
  </a-space>
</template>
```

### 小型进度条

在文字周围的进度条。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-progress type="line" :percent="30" size="mini" />
    <a-progress type="line" :percent="70" size="mini" status="warning" />
    <a-progress type="line" :percent="100" size="mini" status="success" />
  </a-space>
</template>
```

### 步骤进度条

步骤形式的进度条。

```vue
<script setup lang="ts">
const current = $ref(2)

const steps = [
  { title: '待支付', description: '等待支付' },
  { title: '已支付', description: '支付完成' },
  { title: '配送中', description: '正在配送' },
  { title: '已完成', description: '订单完成' },
]
</script>

<template>
  <a-progress
    type="steps"
    :steps="steps.length"
    :current="current"
  />
  <a-space class="mt-4">
    <a-button @click="current = Math.max(0, current - 1)">上一步</a-button>
    <a-button @click="current = Math.min(steps.length - 1, current + 1)">下一步</a-button>
  </a-space>
</template>
```

## API

### Progress Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| type | 类型 | `'line' \| 'circle' \| 'steps'` | `'line'` |
| percent | 百分比 | `number` | `0` |
| status | 状态 | `'normal' \| 'success' \| 'warning' \| 'danger'` | `-` |
| size | 尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |
| width | 宽度（circle 类型） | `number` | `-` |
| stroke-width | 进度条线的宽度 | `number` | `-` |
| color | 进度条颜色 | `string \| object` | `-` |
| track-color | 轨道颜色 | `string` | `-` |
| show-text | 是否显示文字 | `boolean` | `true` |
| animation | 是否显示动画 | `boolean` | `false` |
| steps | 步骤数（steps 类型） | `number` | `-` |
| current | 当前步骤（steps 类型） | `number` | `-` |

### Progress Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| text | 文字 | percent: `number` |

## 最佳实践

### 1. 选择合适的类型

```vue
<!-- ✅ 文件上传：使用 line 类型 -->
<a-progress type="line" :percent="uploadPercent" />

<!-- ✅ 数据统计：使用 circle 类型 -->
<a-progress type="circle" :percent="storagePercent" />

<!-- ✅ 流程步骤：使用 steps 类型 -->
<a-progress type="steps" :steps="4" :current="currentStep" />
```

### 2. 合理的状态显示

```vue
<script setup lang="ts">
const percent = $ref(75)
const status = computed(() => {
  if (percent >= 100) return 'success'
  if (percent >= 90) return 'warning'
  if (percent >= 100 && hasError) return 'danger'
  return 'normal'
})
</script>

<template>
  <a-progress :percent="percent" :status="status" />
</template>
```

### 3. 文件上传进度

```vue
<script setup lang="ts">
const fileList = $ref([
  { name: 'file1.pdf', percent: 100, status: 'success' },
  { name: 'file2.pdf', percent: 60, status: 'normal' },
  { name: 'file3.pdf', percent: 0, status: 'danger' },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <div v-for="file in fileList" :key="file.name">
      <div class="flex justify-between mb-1">
        <span>{{ file.name }}</span>
        <span>{{ file.percent }}%</span>
      </div>
      <a-progress
        :percent="file.percent"
        :status="file.status"
        size="small"
      />
    </div>
  </a-space>
</template>
```

### 4. 动态更新进度

```vue
<script setup lang="ts">
let percent = $ref(0)
let timer: number | null = null

function startProgress() {
  stopProgress()
  percent = 0
  timer = setInterval(() => {
    if (percent < 100) {
      percent += 1
    }
    else {
      stopProgress()
    }
  }, 100) as unknown as number
}

function stopProgress() {
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

onUnmounted(() => {
  stopProgress()
})
</script>

<template>
  <a-space direction="vertical">
    <a-progress :percent="percent" :animation="percent < 100" />
    <a-space>
      <a-button type="primary" @click="startProgress">开始</a-button>
      <a-button @click="stopProgress">停止</a-button>
    </a-space>
  </a-space>
</template>
```

## 常见问题

### 1. 如何自定义颜色？

```vue
<template>
  <!-- 使用颜色字符串 -->
  <a-progress :percent="50" color="#f53f3f" />
  
  <!-- 使用渐变色 -->
  <a-progress
    :percent="50"
    :color="{
      '0%': '#165dff',
      '100%': '#00b42a',
    }"
  />
  
  <!-- 使用函数 -->
  <a-progress
    :percent="50"
    :color="(percent) => {
      if (percent < 30) return '#f53f3f'
      if (percent < 70) return '#ff7d00'
      return '#00b42a'
    }"
  />
</template>
```

### 2. 如何隐藏百分比文字？

```vue
<template>
  <a-progress :percent="50" :show-text="false" />
</template>
```

### 3. 如何显示自定义文字？

```vue
<template>
  <a-progress :percent="75">
    <template #text="percent">
      已完成 {{ percent }}%
    </template>
  </a-progress>
</template>
```

### 4. 如何调整圆环大小？

```vue
<template>
  <!-- 使用 size 属性 -->
  <a-progress type="circle" :percent="50" size="large" />
  
  <!-- 使用 width 属性自定义 -->
  <a-progress type="circle" :percent="50" :width="120" />
</template>
```

## 与其他组件的配合

### 配合上传组件使用

```vue
<script setup lang="ts">
const fileList = $ref([
  { uid: '1', name: 'file1.pdf', percent: 100, status: 'done' },
  { uid: '2', name: 'file2.pdf', percent: 60, status: 'uploading' },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-upload
      :file-list="fileList"
      :show-file-list="false"
    />
    
    <div v-for="file in fileList" :key="file.uid" class="upload-item">
      <div class="flex items-center justify-between mb-1">
        <a-space>
          <i class="icon-park-outline:file" />
          <span>{{ file.name }}</span>
        </a-space>
        <a-button
          v-if="file.status === 'done'"
          type="text"
          status="success"
          size="small"
        >
          <template #icon><i class="icon-park-outline:check" /></template>
        </a-button>
      </div>
      <a-progress
        v-if="file.status === 'uploading'"
        :percent="file.percent"
        size="small"
        :show-text="false"
      />
    </div>
  </a-space>
</template>
```

### 配合卡片使用

```vue
<template>
  <a-card title="存储空间">
    <a-space direction="vertical" fill>
      <div class="flex items-center justify-between">
        <span>已使用空间</span>
        <span>75GB / 100GB</span>
      </div>
      <a-progress :percent="75" status="warning" />
      <a-button type="primary" long>升级空间</a-button>
    </a-space>
  </a-card>
</template>
```

### 配合步骤条使用

```vue
<script setup lang="ts">
const current = $ref(1)

const steps = [
  { title: '提交订单', status: 'finish' },
  { title: '支付订单', status: 'process' },
  { title: '配送中', status: 'wait' },
  { title: '已完成', status: 'wait' },
]
</script>

<template>
  <a-space direction="vertical" fill>
    <a-steps :current="current">
      <a-step v-for="step in steps" :key="step.title" :title="step.title" />
    </a-steps>
    
    <a-progress
      type="steps"
      :steps="steps.length"
      :current="current"
    />
    
    <a-space>
      <a-button @click="current = Math.max(0, current - 1)">上一步</a-button>
      <a-button type="primary" @click="current = Math.min(steps.length - 1, current + 1)">下一步</a-button>
    </a-space>
  </a-space>
</template>
```
