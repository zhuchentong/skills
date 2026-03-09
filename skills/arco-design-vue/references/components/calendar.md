# Calendar 日历

按照日历形式展示数据或信息的容器。

## 何时使用

- 当数据是日期或时间，需要展示相关信息时。
- 当需要展示日历及其相关操作时。

## 代码示例

### 基础用法

基础日历。

```vue
<script setup lang="ts">
const value = $ref(Date.now())
</script>

<template>
  <a-calendar v-model="value" />
</template>
```

### 事件

日历事件。

```vue
<script setup lang="ts">
const value = $ref(Date.now())

function handleSelect(value: Date) {
  console.log('选择日期:', value)
  Message.info(`选择了 ${value.toLocaleDateString()}`)
}
</script>

<template>
  <a-calendar v-model="value" @select="handleSelect" />
</template>
```

### 自定义渲染

自定义渲染日期单元格。

```vue
<script setup lang="ts">
const value = $ref(Date.now())

const schedule = {
  '2023-01-01': ['任务 1', '任务 2'],
  '2023-01-05': ['任务 3'],
}
</script>

<template>
  <a-calendar v-model="value">
    <template #date="{ date }">
      <div>{{ date.getDate() }}</div>
      <div v-if="schedule[date.toISOString().split('T')[0]]" class="text-xs text-blue-500">
        {{ schedule[date.toISOString().split('T')[0]].length }} 个任务
      </div>
    </template>
  </a-calendar>
</template>
```

### 自定义头部

自定义头部。

```vue
<script setup lang="ts">
const value = $ref(Date.now())
</script>

<template>
  <a-calendar v-model="value">
    <template #title="{ year, month }">
      <div class="text-lg font-bold">{{ year }} 年 {{ month + 1 }} 月</div>
    </template>
  </a-calendar>
</template>
```

### 范围选择

范围选择。

```vue
<script setup lang="ts">
const range = $ref([Date.now(), Date.now() + 1000 * 60 * 60 * 24 * 7])
</script>

<template>
  <a-calendar v-model="range" range />
</template>
```

## API

### Calendar Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `Date \| number \| Date[]` | `-` |
| default-value | 默认值 | `Date \| number` | `-` |
| panel | 面板模式 | `'day' \| 'week' \| 'month' \| 'year'` | `'day'` |
| range | 是否为范围选择 | `boolean` | `false` |
| date-render | 自定义日期渲染 | `(data: { date: Date; year: number; month: number }) => VNode` | `-` |
| disabled-date | 不可选日期 | `(date: Date) => boolean` | `-` |
| modes | 显示的模式 | `string[]` | `-` |

### Calendar Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| select | 选择日期时触发 | date: `Date` |
| select-header | 点击头部时触发 | date: `Date`, mode: `string` |
| panel-change | 面板模式改变时触发 | mode: `'day' \| 'week' \| 'month' \| 'year'` |

### Calendar Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| title | 标题 | { year: number, month: number } |
| date | 日期单元格 | { date: Date, year: number, month: number } |

## 最佳实践

### 1. 日程管理

```vue
<script setup lang="ts">
const value = $ref(Date.now())

const events = $ref({
  '2024-01-15': [
    { time: '09:00', title: '团队会议' },
    { time: '14:00', title: '项目评审' },
  ],
  '2024-01-20': [
    { time: '10:00', title: '客户拜访' },
  ],
})

function getEventCount(date: Date) {
  const dateStr = date.toISOString().split('T')[0]
  return events[dateStr]?.length || 0
}

function handleSelect(date: Date) {
  const dateStr = date.toISOString().split('T')[0]
  const dayEvents = events[dateStr]
  if (dayEvents && dayEvents.length > 0) {
    dayEvents.forEach(event => {
      console.log(`${event.time} - ${event.title}`)
    })
  }
}
</script>

<template>
  <a-calendar v-model="value" @select="handleSelect">
    <template #date="{ date }">
      <div class="calendar-date">
        <div>{{ date.getDate() }}</div>
        <a-badge v-if="getEventCount(date) > 0" :count="getEventCount(date)" />
      </div>
    </template>
  </a-calendar>
</template>

<style scoped>
.calendar-date {
  position: relative;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
</style>
```

### 2. 考勤日历

```vue
<script setup lang="ts">
const value = $ref(Date.now())

const attendance = $ref({
  '2024-01-02': 'present', // 出勤
  '2024-01-03': 'present',
  '2024-01-04': 'absent', // 缺勤
  '2024-01-05': 'late', // 迟到
  '2024-01-08': 'present',
})

function getAttendanceStatus(date: Date) {
  const dateStr = date.toISOString().split('T')[0]
  return attendance[dateStr]
}

function getAttendanceColor(status: string) {
  switch (status) {
    case 'present': return '#00b42a'
    case 'absent': return '#f53f3f'
    case 'late': return '#ff7d00'
    default: return 'transparent'
  }
}
</script>

<template>
  <a-calendar v-model="value">
    <template #date="{ date }">
      <div
        class="attendance-cell"
        :style="{ backgroundColor: getAttendanceColor(getAttendanceStatus(date)) }"
      >
        {{ date.getDate() }}
      </div>
    </template>
  </a-calendar>
</template>

<style scoped>
.attendance-cell {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
  color: white;
}
</style>
```

### 3. 任务日历

```vue
<script setup lang="ts">
const value = $ref(Date.now())

const tasks = $ref({
  '2024-01-10': [
    { title: '完成报告', priority: 'high' },
    { title: '发送邮件', priority: 'low' },
  ],
  '2024-01-12': [
    { title: '团队会议', priority: 'medium' },
  ],
})

function getPriorityColor(priority: string) {
  switch (priority) {
    case 'high': return '#f53f3f'
    case 'medium': return '#ff7d00'
    case 'low': return '#00b42a'
    default: return '#c9cdd4'
  }
}
</script>

<template>
  <a-calendar v-model="value">
    <template #date="{ date }">
      <div class="task-cell">
        <div>{{ date.getDate() }}</div>
        <div v-if="tasks[date.toISOString().split('T')[0]]" class="task-indicators">
          <div
            v-for="(task, index) in tasks[date.toISOString().split('T')[0]]"
            :key="index"
            class="task-dot"
            :style="{ backgroundColor: getPriorityColor(task.priority) }"
          />
        </div>
      </div>
    </template>
  </a-calendar>
</template>

<style scoped>
.task-cell {
  height: 100%;
  padding: 4px;
}

.task-indicators {
  display: flex;
  gap: 2px;
  margin-top: 4px;
}

.task-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
}
</style>
```

## 常见问题

### 1. 如何禁用特定日期？

使用 `disabled-date`：

```vue
<script setup lang="ts">
function disabledDate(date: Date) {
  // 禁用周末
  const day = date.getDay()
  return day === 0 || day === 6
}
</script>

<template>
  <a-calendar :disabled-date="disabledDate" />
</template>
```

### 2. 如何自定义日期样式？

使用 `date` 插槽：

```vue
<template>
  <a-calendar>
    <template #date="{ date }">
      <div :class="{ 'is-today': isToday(date) }">
        {{ date.getDate() }}
      </div>
    </template>
  </a-calendar>
</template>

<script setup lang="ts">
function isToday(date: Date) {
  const today = new Date()
  return date.toDateString() === today.toDateString()
}
</script>
```

### 3. 如何获取当前选择的日期？

通过 `v-model`：

```vue
<script setup lang="ts">
const value = $ref(Date.now())

watch(value, (newVal) => {
  console.log('选择的日期:', new Date(newVal))
})
</script>

<template>
  <a-calendar v-model="value" />
</template>
```

### 4. 如何切换不同的面板模式？

```vue
<script setup lang="ts">
let panel = $ref<'day' | 'month' | 'year'>('day')

function handlePanelChange(newPanel: string) {
  panel.value = newPanel as any
}
</script>

<template>
  <a-calendar
    :panel="panel"
    @panel-change="handlePanelChange"
  />
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const value = $ref(Date.now())
</script>

<template>
  <a-card title="日程安排">
    <a-calendar v-model="value" />
  </a-card>
</template>
```

### 配合模态框使用

```vue
<script setup lang="ts">
let visible = $ref(false)
const selectedDate = $ref(Date.now())

function handleSelect(date: Date) {
  selectedDate.value = date.getTime()
  console.log('选择日期:', date)
  visible.value = false
}
</script>

<template>
  <a-button @click="visible = true">选择日期</a-button>
  
  <a-modal v-model:visible="visible" title="选择日期" :footer="false">
    <a-calendar v-model="selectedDate" @select="handleSelect" />
  </a-modal>
</template>
```

### 配合描述列表使用

```vue
<script setup lang="ts">
const selectedDate = $ref(Date.now())
const events = $ref(['事件 1', '事件 2'])
</script>

<template>
  <a-row :gutter="16">
    <a-col :span="16">
      <a-calendar v-model="selectedDate" />
    </a-col>
    <a-col :span="8">
      <a-card title="当日事件">
        <a-list :bordered="false">
          <a-list-item v-for="event in events" :key="event">
            {{ event }}
          </a-list-item>
        </a-list>
      </a-card>
    </a-col>
  </a-row>
</template>
```
