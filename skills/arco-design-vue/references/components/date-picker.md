# DatePicker 日期选择器组件

DatePicker 是常用的日期选择组件，支持多种日期格式和选择模式。

## 目录

- [基础用法](#基础用法)
- [选择器类型](#选择器类型)
- [日期范围](#日期范围)
- [快捷选择](#快捷选择)
- [禁用日期](#禁用日期)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单日期选择

```vue
<template>
  <a-date-picker v-model="value" placeholder="请选择日期" />
</template>

<script setup lang="ts">
const value = ref('')
</script>
```

### 带时间选择

```vue
<template>
  <a-date-picker 
    v-model="value"
    show-time
    format="YYYY-MM-DD HH:mm:ss"
    placeholder="请选择日期时间"
  />
</template>

<script setup lang="ts">
const value = ref('')
</script>
```

### 带标签的日期选择器

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="birthday" label="出生日期">
      <a-date-picker 
        v-model="form.birthday"
        placeholder="请选择出生日期"
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  birthday: ''
})
</script>
```

## 选择器类型

### 日期选择

```vue
<template>
  <a-date-picker 
    v-model="date"
    placeholder="选择日期"
  />
</template>
```

### 月份选择

```vue
<template>
  <a-month-picker 
    v-model="month"
    placeholder="选择月份"
  />
</template>
```

### 年份选择

```vue
<template>
  <a-year-picker 
    v-model="year"
    placeholder="选择年份"
  />
</template>
```

### 季度选择

```vue
<template>
  <a-quarter-picker 
    v-model="quarter"
    placeholder="选择季度"
  />
</template>
```

### 周选择

```vue
<template>
  <a-week-picker 
    v-model="week"
    placeholder="选择周"
  />
</template>
```

### 不同尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-date-picker size="mini" placeholder="迷你尺寸" />
    <a-date-picker size="small" placeholder="小型尺寸" />
    <a-date-picker size="medium" placeholder="中型尺寸" />
    <a-date-picker size="large" placeholder="大型尺寸" />
  </a-space>
</template>
```

### 不同状态

```vue
<template>
  <a-space direction="vertical">
    <!-- 禁用状态 -->
    <a-date-picker disabled placeholder="禁用状态" />
    
    <!-- 错误状态 -->
    <a-date-picker error placeholder="错误状态" />
    
    <!-- 只读状态 -->
    <a-date-picker readonly placeholder="只读状态" />
  </a-space>
</template>
```

## 日期范围

### 基础范围选择

```vue
<template>
  <a-range-picker 
    v-model="range"
    placeholder="选择日期范围"
  />
</template>

<script setup lang="ts">
const range = ref([])
</script>
```

### 带时间的范围选择

```vue
<template>
  <a-range-picker 
    v-model="range"
    show-time
    format="YYYY-MM-DD HH:mm:ss"
    placeholder="选择日期时间范围"
  />
</template>
```

### 自定义分隔符

```vue
<template>
  <a-range-picker 
    v-model="range"
    separator="至"
    placeholder="选择日期范围"
  />
</template>
```

### 范围选择模式

```vue
<template>
  <a-space direction="vertical">
    <!-- 日期范围 -->
    <a-range-picker 
      v-model="dateRange"
      placeholder="选择日期范围"
    />
    
    <!-- 月份范围 -->
    <a-range-picker 
      v-model="monthRange"
      mode="month"
      placeholder="选择月份范围"
    />
    
    <!-- 年份范围 -->
    <a-range-picker 
      v-model="yearRange"
      mode="year"
      placeholder="选择年份范围"
    />
  </a-space>
</template>
```

## 快捷选择

### 基础快捷选项

```vue
<template>
  <a-date-picker 
    v-model="value"
    :shortcuts="shortcuts"
    placeholder="请选择日期"
  />
</template>

<script setup lang="ts">
const shortcuts = [
  {
    label: '今天',
    value: () => new Date()
  },
  {
    label: '昨天',
    value: () => {
      const date = new Date()
      date.setTime(date.getTime() - 3600 * 1000 * 24)
      return date
    }
  },
  {
    label: '明天',
    value: () => {
      const date = new Date()
      date.setTime(date.getTime() + 3600 * 1000 * 24)
      return date
    }
  }
]
</script>
```

### 范围快捷选项

```vue
<template>
  <a-range-picker 
    v-model="range"
    :shortcuts="shortcuts"
    placeholder="请选择日期范围"
  />
</template>

<script setup lang="ts">
const shortcuts = [
  {
    label: '今天',
    value: () => [new Date(), new Date()]
  },
  {
    label: '最近7天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24 * 7)
      return [start, end]
    }
  },
  {
    label: '最近30天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24 * 30)
      return [start, end]
    }
  },
  {
    label: '本月',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setDate(1)
      return [start, end]
    }
  }
]
</script>
```

### 快捷选项位置

```vue
<template>
  <a-space direction="vertical">
    <!-- 左侧 -->
    <a-date-picker 
      v-model="value"
      :shortcuts="shortcuts"
      shortcuts-position="left"
      placeholder="左侧快捷选项"
    />
    
    <!-- 底部 -->
    <a-date-picker 
      v-model="value"
      :shortcuts="shortcuts"
      shortcuts-position="bottom"
      placeholder="底部快捷选项"
    />
    
    <!-- 右侧 -->
    <a-date-picker 
      v-model="value"
      :shortcuts="shortcuts"
      shortcuts-position="right"
      placeholder="右侧快捷选项"
    />
  </a-space>
</template>
```

## 禁用日期

### 禁用特定日期

```vue
<template>
  <a-date-picker 
    v-model="value"
    :disabled-date="disabledDate"
    placeholder="只能选择今天之后"
  />
</template>

<script setup lang="ts">
const disabledDate = (current: Date) => {
  return current && current < new Date()
}
</script>
```

### 禁用范围日期

```vue
<template>
  <a-range-picker 
    v-model="range"
    :disabled-date="disabledDate"
    placeholder="限制日期范围"
  />
</template>

<script setup lang="ts">
const disabledDate = (current: Date, type: 'start' | 'end') => {
  const now = new Date()
  const threeMonthsLater = new Date()
  threeMonthsLater.setMonth(threeMonthsLater.getMonth() + 3)
  
  return current < now || current > threeMonthsLater
}
</script>
```

### 禁用时间

```vue
<template>
  <a-date-picker 
    v-model="value"
    show-time
    :disabled-time="disabledTime"
    placeholder="禁用特定时间"
  />
</template>

<script setup lang="ts">
const disabledTime = (current: Date) => {
  return {
    disabledHours: () => [0, 1, 2, 3, 4, 5, 6, 22, 23],
    disabledMinutes: () => [],
    disabledSeconds: () => []
  }
}
</script>
```

## 最佳实践

### 1. 可清除

```vue
<template>
  <a-date-picker 
    v-model="value"
    allow-clear
    placeholder="可以清除"
  />
</template>
```

### 2. 自定义格式

```vue
<template>
  <a-space direction="vertical">
    <!-- 中文格式 -->
    <a-date-picker 
      v-model="value1"
      format="YYYY年MM月DD日"
      placeholder="中文格式"
    />
    
    <!-- 时间戳格式 -->
    <a-date-picker 
      v-model="value2"
      value-format="timestamp"
      placeholder="时间戳格式"
    />
    
    <!-- Date 对象 -->
    <a-date-picker 
      v-model="value3"
      value-format="Date"
      placeholder="Date对象"
    />
  </a-space>
</template>
```

### 3. 一周的起始日

```vue
<template>
  <a-date-picker 
    v-model="value"
    :day-start-of-week="1"
    placeholder="周一为起始日"
  />
</template>
```

### 4. 表单验证

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="birthday" label="出生日期">
      <a-date-picker 
        v-model="form.birthday"
        placeholder="请选择出生日期"
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({ birthday: '' })
const rules = {
  birthday: [
    { required: true, message: '请选择出生日期' }
  ]
}
</script>
```

### 5. 默认日期

```vue
<template>
  <a-date-picker 
    v-model="value"
    :default-value="defaultDate"
    placeholder="默认今天"
  />
</template>

<script setup lang="ts">
const value = ref('')
const defaultDate = ref(new Date())
</script>
```

### 6. 动态快捷选项

```vue
<template>
  <a-range-picker 
    v-model="range"
    :shortcuts="dynamicShortcuts"
    placeholder="动态快捷选项"
  />
</template>

<script setup lang="ts">
const range = ref([])

const dynamicShortcuts = computed(() => {
  const now = new Date()
  const year = now.getFullYear()
  
  return [
    {
      label: '本周',
      value: () => {
        const start = new Date(now)
        start.setDate(now.getDate() - now.getDay())
        return [start, now]
      }
    },
    {
      label: '本月',
      value: () => {
        const start = new Date(year, now.getMonth(), 1)
        return [start, now]
      }
    },
    {
      label: '本季度',
      value: () => {
        const quarter = Math.floor(now.getMonth() / 3)
        const start = new Date(year, quarter * 3, 1)
        return [start, now]
      }
    }
  ]
})
</script>
```

## 常见问题

### 1. 日期格式问题

**问题**: 日期显示格式不正确

**解决**: 使用 format 属性

```vue
<template>
  <a-date-picker 
    v-model="value"
    format="YYYY-MM-DD"
    value-format="YYYY-MM-DD"
  />
</template>
```

### 2. 时区问题

**问题**: 日期时间显示时区不对

**解决**: 使用时间戳或 Date 对象

```vue
<template>
  <a-date-picker 
    v-model="value"
    value-format="timestamp"
  />
</template>
```

### 3. 范围选择类型错误

**问题**: 范围选择器 v-model 类型不匹配

**解决**: 使用数组类型

```vue
<script setup lang="ts">
// ❌ 错误：使用字符串
const range = ref('')

// ✅ 正确：使用数组
const range = ref<string[]>([])
</script>

<template>
  <a-range-picker v-model="range" />
</template>
```

### 4. 快捷选项不生效

**问题**: 快捷选项点击后没有反应

**解决**: 确保 value 是函数或正确的日期格式

```vue
<script setup lang="ts">
// ✅ 正确：使用函数返回日期
const shortcuts = [
  {
    label: '今天',
    value: () => new Date()
  }
]
</script>
```

### 5. 下拉菜单定位问题

**问题**: 下拉菜单被遮挡

**解决**: 使用 position 属性

```vue
<template>
  <a-date-picker 
    v-model="value"
    position="top"
  />
</template>
```

## 完整示例

```vue
<template>
  <div class="date-picker-demo">
    <a-form :model="form" layout="vertical">
      <!-- 日期选择 -->
      <a-form-item field="date" label="日期">
        <a-date-picker 
          v-model="form.date"
          :shortcuts="dateShortcuts"
          placeholder="请选择日期"
          style="width: 100%"
        />
      </a-form-item>
      
      <!-- 日期时间选择 -->
      <a-form-item field="datetime" label="日期时间">
        <a-date-picker 
          v-model="form.datetime"
          show-time
          format="YYYY-MM-DD HH:mm:ss"
          placeholder="请选择日期时间"
          style="width: 100%"
        />
      </a-form-item>
      
      <!-- 日期范围选择 -->
      <a-form-item field="daterange" label="日期范围">
        <a-range-picker 
          v-model="form.daterange"
          :shortcuts="rangeShortcuts"
          placeholder="请选择日期范围"
          style="width: 100%"
        />
      </a-form-item>
      
      <!-- 月份选择 -->
      <a-form-item field="month" label="月份">
        <a-month-picker 
          v-model="form.month"
          placeholder="请选择月份"
          style="width: 100%"
        />
      </a-form-item>
      
      <!-- 年份选择 -->
      <a-form-item field="year" label="年份">
        <a-year-picker 
          v-model="form.year"
          placeholder="请选择年份"
          style="width: 100%"
        />
      </a-form-item>
      
      <!-- 禁用未来日期 -->
      <a-form-item field="birthday" label="出生日期">
        <a-date-picker 
          v-model="form.birthday"
          :disabled-date="disabledFutureDate"
          placeholder="不能选择未来日期"
          style="width: 100%"
        />
      </a-form-item>
      
      <a-form-item>
        <a-space>
          <a-button type="primary" @click="handleSubmit">提交</a-button>
          <a-button @click="handleReset">重置</a-button>
        </a-space>
      </a-form-item>
    </a-form>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const form = reactive({
  date: '',
  datetime: '',
  daterange: [],
  month: '',
  year: '',
  birthday: ''
})

// 日期快捷选项
const dateShortcuts = [
  {
    label: '今天',
    value: () => new Date()
  },
  {
    label: '昨天',
    value: () => {
      const date = new Date()
      date.setTime(date.getTime() - 3600 * 1000 * 24)
      return date
    }
  },
  {
    label: '明天',
    value: () => {
      const date = new Date()
      date.setTime(date.getTime() + 3600 * 1000 * 24)
      return date
    }
  }
]

// 范围快捷选项
const rangeShortcuts = [
  {
    label: '今天',
    value: () => [new Date(), new Date()]
  },
  {
    label: '最近7天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24 * 7)
      return [start, end]
    }
  },
  {
    label: '最近30天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24 * 30)
      return [start, end]
    }
  },
  {
    label: '本月',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setDate(1)
      return [start, end]
    }
  }
]

// 禁用未来日期
const disabledFutureDate = (current: Date) => {
  return current && current > new Date()
}

const handleSubmit = () => {
  Message.success('提交成功')
  console.log('Form:', form)
}

const handleReset = () => {
  Object.assign(form, {
    date: '',
    datetime: '',
    daterange: [],
    month: '',
    year: '',
    birthday: ''
  })
}
</script>

<style scoped>
.date-picker-demo {
  max-width: 600px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/date-picker)
- [DatePicker API](https://arco.design/vue/component/date-picker#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/date-picker/interface.d.ts)
