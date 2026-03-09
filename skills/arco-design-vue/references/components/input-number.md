# InputNumber 数字输入框

用于输入数字。

## 何时使用

- 当需要获取标准数字时。

## 代码示例

### 基础用法

基础数字输入框。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-input-number v-model="value" :style="{ width: '200px' }" />
</template>
```

### 精度

设置精度。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-space direction="vertical">
    <a-input-number v-model="value" :precision="2" :style="{ width: '200px' }" />
  </a-space>
</template>
```

### 范围

设置数字范围。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-input-number
    v-model="value"
    :min="0"
    :max="100"
    :style="{ width: '200px' }"
  />
</template>
```

### 步长

设置步长。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-space direction="vertical">
    <a-input-number
      v-model="value"
      :step="5"
      :style="{ width: '200px' }"
    />
  </a-space>
</template>
```

### 按钮

隐藏按钮。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-input-number
    v-model="value"
    :hide-button="true"
    :style="{ width: '200px' }"
  />
</template>
```

### 尺寸

不同尺寸。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-space direction="vertical">
    <a-input-number v-model="value" size="mini" :style="{ width: '200px' }" />
    <a-input-number v-model="value" size="small" :style="{ width: '200px' }" />
    <a-input-number v-model="value" size="large" :style="{ width: '200px' }" />
  </a-space>
</template>
```

### 格式化

格式化显示。

```vue
<script setup lang="ts">
const value = $ref(1000)

function formatValue(value: number) {
  return `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')
}

function parseValue(value: string) {
  return value.replace(/,/g, '')
}
</script>

<template>
  <a-input-number
    v-model="value"
    :format="formatValue"
    :parser="parseValue"
    :style="{ width: '200px' }"
  />
</template>
```

## API

### InputNumber Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `number` | `-` |
| default-value | 默认值 | `number` | `-` |
| min | 最小值 | `number` | `-Infinity` |
| max | 最大值 | `number` | `Infinity` |
| step | 步长 | `number` | `1` |
| precision | 精度 | `number` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| error | 是否为错误状态 | `boolean` | `false` |
| placeholder | 输入提示 | `string` | `-` |
| hide-button | 是否隐藏按钮 | `boolean` | `false` |
| size | 输入框尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |
| allow-clear | 是否允许清空 | `boolean` | `false` |
| readonly | 是否只读 | `boolean` | `false` |
| mode | 模式 | `'embed' \| 'button'` | `'embed'` |
| formatter | 定义输入值展示 | `(value: number \| string) => string` | `-` |
| parser | 从 formatter 转换为数字，和 formatter 搭配使用 | `(value: string) => number` | `-` |

### InputNumber Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 值发生改变时触发 | value: `number`, ev: `Event` |
| focus | 聚焦时触发 | ev: `FocusEvent` |
| blur | 失焦时触发 | ev: `FocusEvent` |
| clear | 点击清除按钮时触发 | ev: `Event` |
| input | 输入时触发 | value: `number`, inputEvent: `InputEvent` |
| step | 点击步进按钮时触发 | value: `number`, ev: `Event` |

### InputNumber Methods

| 方法名 | 说明 | 参数 |
|--------|------|------|
| focus | 使输入框获取焦点 | - |
| blur | 使输入框失去焦点 | - |

## 最佳实践

### 1. 数量输入

```vue
<script setup lang="ts">
const quantity = $ref(1)
const maxQuantity = 10
</script>

<template>
  <a-form-item label="数量">
    <a-input-number
      v-model="quantity"
      :min="1"
      :max="maxQuantity"
      :style="{ width: '150px' }"
    />
    <span class="ml-2 text-gray-500">最大 {{ maxQuantity }}</span>
  </a-form-item>
</template>
```

### 2. 价格输入

```vue
<script setup lang="ts">
const price = $ref(0)

function formatPrice(value: number) {
  return `¥ ${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')
}

function parsePrice(value: string) {
  return Number(value.replace(/¥\s?|(,*)/g, ''))
}
</script>

<template>
  <a-form-item label="价格">
    <a-input-number
      v-model="price"
      :min="0"
      :precision="2"
      :formatter="formatPrice"
      :parser="parsePrice"
      :style="{ width: '200px' }"
    />
  </a-form-item>
</template>
```

### 3. 百分比输入

```vue
<script setup lang="ts">
const percent = $ref(0)
</script>

<template>
  <a-input-number
    v-model="percent"
    :min="0"
    :max="100"
    :style="{ width: '150px' }"
  >
    <template #suffix>%</template>
  </a-input-number>
</template>
```

### 4. 大数输入

```vue
<script setup lang="ts">
const value = $ref(1000000)

function formatNumber(value: number) {
  return `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')
}

function parseNumber(value: string) {
  return Number(value.replace(/,/g, ''))
}
</script>

<template>
  <a-input-number
    v-model="value"
    :formatter="formatNumber"
    :parser="parseNumber"
    :style="{ width: '250px' }"
  />
</template>
```

## 常见问题

### 1. 如何限制只能输入整数？

设置 `precision="0"`：

```vue
<template>
  <a-input-number v-model="value" :precision="0" />
</template>
```

### 2. 如何禁用键盘输入，只允许通过按钮改变？

设置 `readonly`：

```vue
<template>
  <a-input-number v-model="value" readonly />
</template>
```

### 3. 如何自定义步进按钮？

使用 `mode="button"`：

```vue
<template>
  <a-input-number v-model="value" mode="button" />
</template>
```

### 4. 如何处理空值？

```vue
<script setup lang="ts">
const value = $ref<number | undefined>(undefined)
</script>

<template>
  <a-input-number
    v-model="value"
    :allow-clear="true"
    placeholder="请输入"
  />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  age: 0,
  salary: 0,
})

function formatSalary(value: number) {
  return `¥ ${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')
}

function parseSalary(value: string) {
  return Number(value.replace(/¥\s?|(,*)/g, ''))
}
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="年龄">
      <a-input-number
        v-model="form.age"
        :min="0"
        :max="150"
        :style="{ width: '200px' }"
      />
    </a-form-item>
    
    <a-form-item label="薪资">
      <a-input-number
        v-model="form.salary"
        :min="0"
        :precision="2"
        :formatter="formatSalary"
        :parser="parseSalary"
        :style="{ width: '200px' }"
      />
    </a-form-item>
  </a-form>
</template>
```

### 配合表格使用

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, name: '商品 1', quantity: 1 },
  { id: 2, name: '商品 2', quantity: 2 },
])

function updateQuantity(record: any, value: number) {
  record.quantity = value
}
</script>

<template>
  <a-table :data="data">
    <a-table-column title="名称" data-index="name" />
    <a-table-column title="数量" data-index="quantity">
      <template #cell="{ record }">
        <a-input-number
          v-model="record.quantity"
          :min="1"
          :max="99"
          size="small"
          style="width: 100px"
        />
      </template>
    </a-table-column>
  </a-table>
</template>
```
