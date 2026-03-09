# Slider 滑动输入条

滑动型输入器，展示当前值和可选范围。

## 何时使用

- 当用户需要在数值区间/自定义区间内进行选择时。

## 代码示例

### 基础用法

基础滑动条。

```vue
<script setup lang="ts">
const value = $ref(10)
</script>

<template>
  <a-slider v-model="value" />
</template>
```

### 范围选择

双滑块实现范围选择。

```vue
<script setup lang="ts">
const value = $ref([10, 50])
</script>

<template>
  <a-slider v-model="value" range />
</template>
```

### 步长

设置步长。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-slider v-model="value" :step="10" />
</template>
```

### 显示标记

显示标记。

```vue
<script setup lang="ts">
const value = $ref(0)
const marks = {
  0: '0°C',
  26: '26°C',
  37: '37°C',
  100: {
    style: { color: '#f53f3f' },
    label: '100°C',
  },
}
</script>

<template>
  <a-slider v-model="value" :marks="marks" />
</template>
```

### 自定义格式

格式化 Tooltip。

```vue
<script setup lang="ts">
const value = $ref(0)

function formatTooltip(value: number) {
  return `${value}%`
}
</script>

<template>
  <a-slider v-model="value" :format-tooltip="formatTooltip" />
</template>
```

### 禁用

禁用状态。

```vue
<script setup lang="ts">
const value = $ref(30)
</script>

<template>
  <a-slider v-model="value" disabled />
</template>
```

### 垂直

垂直方向。

```vue
<script setup lang="ts">
const value = $ref(50)
</script>

<template>
  <a-slider v-model="value" direction="vertical" style="height: 200px" />
</template>
```

## API

### Slider Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `number \| number[]` | `0` |
| default-value | 默认值 | `number \| number[]` | `0` |
| max | 最大值 | `number` | `100` |
| min | 最小值 | `number` | `0` |
| step | 步长 | `number` | `1` |
| range | 是否为范围选择 | `boolean` | `false` |
| disabled | 是否禁用 | `boolean` | `false` |
| marks | 标记 | `object` | `-` |
| show-ticks | 是否显示步长刻度 | `boolean` | `false` |
| direction | 方向 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| show-tooltip | 是否显示 Tooltip | `boolean` | `true` |
| format-tooltip | 格式化 Tooltip 内容 | `(value: number) => string` | `-` |
| reverse | 反向坐标轴 | `boolean` | `false` |

### Slider Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 值发生改变时触发 | value: `number \| number[]` |
| after-change | 拖拽结束且值发生改变时触发 | value: `number \| number[]` |

## 最佳实践

### 1. 音量控制

```vue
<script setup lang="ts">
const volume = $ref(50)

function formatVolume(value: number) {
  return `音量 ${value}%`
}

function handleVolumeChange(value: number) {
  console.log('音量:', value)
}
</script>

<template>
  <a-space>
    <i class="icon-park-outline:volume-low" />
    <a-slider
      v-model="volume"
      :min="0"
      :max="100"
      :format-tooltip="formatVolume"
      style="width: 200px"
      @change="handleVolumeChange"
    />
    <i class="icon-park-outline:volume-high" />
  </a-space>
</template>
```

### 2. 价格范围

```vue
<script setup lang="ts">
const priceRange = $ref([0, 10000])

const marks = {
  0: '¥0',
  5000: '¥5000',
  10000: '¥10000',
}

function formatPrice(value: number) {
  return `¥${value}`
}
</script>

<template>
  <div>
    <div class="mb-2">价格范围</div>
    <a-slider
      v-model="priceRange"
      range
      :min="0"
      :max="10000"
      :step="100"
      :marks="marks"
      :format-tooltip="formatPrice"
    />
    <div class="mt-2 text-center">
      ¥{{ priceRange[0] }} - ¥{{ priceRange[1] }}
    </div>
  </div>
</template>
```

### 3. 透明度调节

```vue
<script setup lang="ts">
const opacity = $ref(100)

function formatOpacity(value: number) {
  return `透明度 ${value}%`
}
</script>

<template>
  <div>
    <a-slider
      v-model="opacity"
      :min="0"
      :max="100"
      :format-tooltip="formatOpacity"
    />
    <div
      :style="{
        marginTop: '16px',
        width: '100%',
        height: '100px',
        background: '#3370ff',
        opacity: opacity / 100,
      }"
    />
  </div>
</template>
```

### 4. 评分范围

```vue
<script setup lang="ts">
const scoreRange = $ref([60, 100])

const marks = {
  0: '0分',
  60: '60分',
  80: '80分',
  100: '100分',
}
</script>

<template>
  <div>
    <div class="mb-2">分数范围</div>
    <a-slider
      v-model="scoreRange"
      range
      :min="0"
      :max="100"
      :marks="marks"
    />
    <div class="mt-2">
      已选择: {{ scoreRange[0] }} - {{ scoreRange[1] }} 分
    </div>
  </div>
</template>
```

## 常见问题

### 1. 如何设置默认值？

```vue
<script setup lang="ts">
const value = $ref(50) // 设置默认值为 50
</script>

<template>
  <a-slider v-model="value" />
</template>
```

### 2. 如何显示刻度？

设置 `show-ticks`：

```vue
<template>
  <a-slider v-model="value" :step="10" show-ticks />
</template>
```

### 3. 如何反转滑块方向？

设置 `reverse`：

```vue
<template>
  <a-slider v-model="value" reverse />
</template>
```

### 4. 如何禁用某个范围？

使用 `marks` 和自定义逻辑：

```vue
<script setup lang="ts">
const value = $ref(50)
</script>

<template>
  <a-slider v-model="value" :min="0" :max="100" />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  volume: 50,
  brightness: 80,
})

function formatValue(value: number) {
  return `${value}%`
}
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="音量">
      <a-slider
        v-model="form.volume"
        :format-tooltip="formatValue"
      />
    </a-form-item>
    <a-form-item label="亮度">
      <a-slider
        v-model="form.brightness"
        :format-tooltip="formatValue"
      />
    </a-form-item>
  </a-form>
</template>
```

### 配合 InputNumber 使用

```vue
<script setup lang="ts">
const value = $ref(50)
</script>

<template>
  <a-space direction="vertical" fill style="width: 100%">
    <a-row :gutter="16">
      <a-col :span="18">
        <a-slider v-model="value" />
      </a-col>
      <a-col :span="6">
        <a-input-number
          v-model="value"
          :min="0"
          :max="100"
          style="width: 100%"
        />
      </a-col>
    </a-row>
  </a-space>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const settings = $ref({
  volume: 50,
  bass: 30,
  treble: 70,
})

function formatValue(value: number) {
  return `${value}%`
}
</script>

<template>
  <a-card title="音效设置">
    <a-space direction="vertical" fill style="width: 100%">
      <div>
        <div class="mb-2">音量</div>
        <a-slider v-model="settings.volume" :format-tooltip="formatValue" />
      </div>
      <div>
        <div class="mb-2">低音</div>
        <a-slider v-model="settings.bass" :format-tooltip="formatValue" />
      </div>
      <div>
        <div class="mb-2">高音</div>
        <a-slider v-model="settings.treble" :format-tooltip="formatValue" />
      </div>
    </a-space>
  </a-card>
</template>
```
