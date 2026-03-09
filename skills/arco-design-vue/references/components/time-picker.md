# TimePicker 时间选择器

用于选择或输入时间。

## 何时使用

- 当用户需要输入一个时间，可以点击标准输入框，弹出时间面板进行选择。

## 代码示例

### 基础用法

基础时间选择。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-time-picker v-model="value" style="width: 200px" />
</template>
```

### 步长

设置步长。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-time-picker
    v-model="value"
    style="width: 200px"
  />
</template>
```

### 格式

设置格式。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-space direction="vertical">
    <a-time-picker v-model="value" format="HH:mm" style="width: 200px" />
    <a-time-picker v-model="value" format="HH:mm:ss" style="width: 200px" />
  </a-space>
</template>
```

### 范围

设置可选范围。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-time-picker
    v-model="value"
    disabled-confirmation
    style="width: 200px"
  />
</template>
```

### 禁用

禁用状态。

```vue
<script setup lang="ts">
const value = $ref('12:00:00')
</script>

<template>
  <a-time-picker v-model="value" disabled style="width: 200px" />
</template>
```

### 尺寸

不同尺寸。

```vue
<script setup lang="ts">
const value = $ref('')
</script>

<template>
  <a-space direction="vertical">
    <a-time-picker v-model="value" size="mini" style="width: 200px" />
    <a-time-picker v-model="value" size="small" style="width: 200px" />
    <a-time-picker v-model="value" size="medium" style="width: 200px" />
    <a-time-picker v-model="value" size="large" style="width: 200px" />
  </a-space>
</template>
```

### 时间范围

时间范围选择。

```vue
<script setup lang="ts">
const value = $ref([])
</script>

<template>
  <a-time-picker
    v-model="value"
    type="time-range"
    style="width: 300px"
  />
</template>
```

## API

### TimePicker Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `string \| Date` | `-` |
| default-value | 默认值 | `string \| Date` | `-` |
| format | 展示格式 | `string` | `'HH:mm:ss'` |
| use12-hours | 12小时制 | `boolean` | `false` |
| hide-disabled-options | 隐藏禁用选项 | `boolean` | `false` |
| disabled-hours | 禁用小时 | `() => number[]` | `-` |
| disabled-minutes | 禁用分钟 | `(selectedHour: number) => number[]` | `-` |
| disabled-seconds | 禁用秒 | `(selectedHour: number, selectedMinute: number) => number[]` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| allow-clear | 是否允许清空 | `boolean` | `true` |
| readonly | 是否只读 | `boolean` | `false` |
| error | 是否为错误状态 | `boolean` | `false` |
| placeholder | 输入提示 | `string` | `-` |
| size | 输入框尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |
| position | 弹出框位置 | `'top' \| 'tl' \| 'tr' \| 'bottom' \| 'bl' \| 'br'` | `'bottom'` |
| type | 选择器类型 | `'time' \| 'time-range'` | `'time'` |
| step | 设置步长 | `{ hour?: number; minute?: number; second?: number }` | `-` |

### TimePicker Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 时间发生改变时触发 | timeString: `string`, time: `Date` |
| select | 选择时间时触发 | timeString: `string`, time: `Date` |
| clear | 点击清除按钮时触发 | - |
| popup-visible-change | 弹出框显示状态改变时触发 | visible: `boolean` |

### TimePicker Methods

| 方法名 | 说明 | 参数 |
|--------|------|------|
| focus | 使输入框获取焦点 | - |
| blur | 使输入框失去焦点 | - |

## 最佳实践

### 1. 会议时间

```vue
<script setup lang="ts">
const form = $ref({
  title: '',
  date: '',
  startTime: '',
  endTime: '',
})

function handleSubmit() {
  console.log('提交:', form)
}
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="会议主题">
      <a-input v-model="form.title" />
    </a-form-item>
    <a-form-item label="会议日期">
      <a-date-picker v-model="form.date" style="width: 100%" />
    </a-form-item>
    <a-form-item label="会议时间">
      <a-time-picker
        v-model="[form.startTime, form.endTime]"
        type="time-range"
        format="HH:mm"
        style="width: 100%"
      />
    </a-form-item>
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>
```

### 2. 营业时间

```vue
<script setup lang="ts">
const businessHours = $ref({
  openTime: '09:00',
  closeTime: '18:00',
})

function disabledHours() {
  return Array.from({ length: 6 }, (_, i) => i) // 禁用 0-5 点
}
</script>

<template>
  <a-form :model="businessHours" layout="inline">
    <a-form-item label="营业开始">
      <a-time-picker
        v-model="businessHours.openTime"
        format="HH:mm"
        :disabled-hours="disabledHours"
        style="width: 150px"
      />
    </a-form-item>
    <a-form-item label="营业结束">
      <a-time-picker
        v-model="businessHours.closeTime"
        format="HH:mm"
        :disabled-hours="disabledHours"
        style="width: 150px"
      />
    </a-form-item>
  </a-form>
</template>
```

### 3. 提醒时间

```vue
<script setup lang="ts">
const reminder = $ref({
  enabled: true,
  time: '09:00',
})

const step = {
  hour: 1,
  minute: 30,
}
</script>

<template>
  <a-space>
    <a-switch v-model="reminder.enabled" />
    <a-time-picker
      v-model="reminder.time"
      format="HH:mm"
      :step="step"
      :disabled="!reminder.enabled"
      style="width: 150px"
    />
  </a-space>
</template>
```

## 常见问题

### 1. 如何只选择小时和分钟？

设置 `format="HH:mm"`：

```vue
<template>
  <a-time-picker v-model="value" format="HH:mm" />
</template>
```

### 2. 如何设置步长？

使用 `step` 属性：

```vue
<script setup lang="ts">
const step = {
  hour: 2,
  minute: 15,
  second: 30,
}
</script>

<template>
  <a-time-picker v-model="value" :step="step" />
</template>
```

### 3. 如何禁用特定时间？

使用 `disabled-hours`、`disabled-minutes`、`disabled-seconds`：

```vue
<script setup lang="ts">
function disabledHours() {
  return [0, 1, 2, 3, 4, 5] // 禁用 0-5 点
}

function disabledMinutes(selectedHour: number) {
  if (selectedHour === 9) {
    return [0, 1, 2, 3, 4, 5] // 9点时禁用 0-5 分
  }
  return []
}
</script>

<template>
  <a-time-picker
    v-model="value"
    :disabled-hours="disabledHours"
    :disabled-minutes="disabledMinutes"
  />
</template>
```

### 4. 如何使用12小时制？

设置 `use12-hours`：

```vue
<template>
  <a-time-picker v-model="value" use12-hours />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  appointmentTime: '',
})

const rules = {
  name: [{ required: true, message: '请输入姓名' }],
  appointmentTime: [{ required: true, message: '请选择时间' }],
}
</script>

<template>
  <a-form :model="form" :rules="rules" layout="vertical">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
    <a-form-item field="appointmentTime" label="预约时间">
      <a-time-picker
        v-model="form.appointmentTime"
        format="HH:mm"
        style="width: 100%"
      />
    </a-form-item>
  </a-form>
</template>
```

### 配合日期选择器使用

```vue
<script setup lang="ts">
const form = $ref({
  datetime: '',
})
</script>

<template>
  <a-form :model="form" layout="inline">
    <a-form-item label="日期">
      <a-date-picker v-model="form.datetime" style="width: 150px" />
    </a-form-item>
    <a-form-item label="时间">
      <a-time-picker v-model="form.datetime" format="HH:mm" style="width: 150px" />
    </a-form-item>
  </a-form>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const schedule = $ref([
  { id: 1, title: '会议', time: '09:00' },
  { id: 2, title: '培训', time: '14:00' },
])
</script>

<template>
  <a-card title="日程安排">
    <a-list>
      <a-list-item v-for="item in schedule" :key="item.id">
        <a-list-item-meta :title="item.title">
          <template #description>
            <a-time-picker
              v-model="item.time"
              format="HH:mm"
              size="small"
              style="width: 120px"
            />
          </template>
        </a-list-item-meta>
      </a-list-item>
    </a-list>
  </a-card>
</template>
```
