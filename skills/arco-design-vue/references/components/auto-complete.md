# AutoComplete 自动补全组件

AutoComplete 组件提供输入框自动补全功能，根据用户输入提供匹配建议。

## 目录

- [基础用法](#基础用法)
- [数据格式](#数据格式)
- [自定义过滤](#自定义过滤)
- [最佳实践](#最佳实践)

## 基础用法

### 简单自动补全

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="options"
    placeholder="请输入内容"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
const value = ref('')
const options = ref(['选项1', '选项2', '选项3'])

const handleSearch = (value: string) => {
  console.log('搜索:', value)
}
</script>
```

### 带清除按钮

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="options"
    placeholder="请输入内容"
    allow-clear
  />
</template>
```

### 禁用状态

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="options"
    disabled
    placeholder="禁用状态"
  />
</template>
```

## 数据格式

### 字符串数组

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="stringOptions"
    placeholder="请输入"
  />
</template>

<script setup lang="ts">
const value = ref('')
const stringOptions = ref([
  '苹果',
  '香蕉',
  '橙子',
  '葡萄',
  '西瓜'
])
</script>
```

### 对象数组

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="objectOptions"
    placeholder="请输入"
    @select="handleSelect"
  />
</template>

<script setup lang="ts">
const value = ref('')
const objectOptions = ref([
  { value: 'apple', label: '苹果' },
  { value: 'banana', label: '香蕉' },
  { value: 'orange', label: '橙子' }
])

const handleSelect = (value: string) => {
  console.log('选择:', value)
}
</script>
```

### 分组选项

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="groupOptions"
    placeholder="请输入"
  />
</template>

<script setup lang="ts">
const value = ref('')
const groupOptions = ref([
  {
    label: '水果',
    options: [
      { value: 'apple', label: '苹果' },
      { value: 'banana', label: '香蕉' }
    ]
  },
  {
    label: '蔬菜',
    options: [
      { value: 'tomato', label: '番茄' },
      { value: 'potato', label: '土豆' }
    ]
  }
])
</script>
```

## 自定义过滤

### 自定义过滤函数

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="filteredOptions"
    :filter-option="filterOption"
    placeholder="请输入"
  />
</template>

<script setup lang="ts">
const value = ref('')
const allOptions = ref(['苹果', '香蕉', '橙子', '葡萄'])
const filteredOptions = ref(allOptions.value)

const filterOption = (inputValue: string, option: any) => {
  return option.toLowerCase().includes(inputValue.toLowerCase())
}

watch(value, (newVal) => {
  if (newVal) {
    filteredOptions.value = allOptions.value.filter(item =>
      item.toLowerCase().includes(newVal.toLowerCase())
    )
  } else {
    filteredOptions.value = allOptions.value
  }
})
</script>
```

### 严格匹配

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="options"
    strict
    placeholder="严格匹配"
  />
</template>
```

### 禁用过滤

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="options"
    :filter-option="false"
    placeholder="手动过滤"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
const value = ref('')
const options = ref([])

const handleSearch = async (inputValue: string) => {
  // 从服务器获取数据
  options.value = await fetchSuggestions(inputValue)
}

const fetchSuggestions = async (keyword: string) => {
  // 模拟 API 请求
  return ['建议1', '建议2', '建议3']
}
</script>
```

## 最佳实践

### 1. 搜索建议

```vue
<template>
  <a-auto-complete
    v-model="keyword"
    :data="suggestions"
    placeholder="搜索用户..."
    allow-clear
    @search="handleSearch"
    @select="handleSelect"
  >
    <template #option="{ data }">
      <a-space>
        <a-avatar :size="24">{{ data.name.charAt(0) }}</a-avatar>
        <span>{{ data.name }}</span>
        <span class="text-gray-400">{{ data.email }}</span>
      </a-space>
    </template>
  </a-auto-complete>
</template>

<script setup lang="ts">
import { debounce } from 'radashi'

const keyword = ref('')
const suggestions = ref([])

const handleSearch = debounce(async (value: string) => {
  if (!value) {
    suggestions.value = []
    return
  }
  
  // 搜索用户
  const users = await searchUsers(value)
  suggestions.value = users.map(user => ({
    value: user.id,
    label: user.name,
    ...user
  }))
}, 300)

const handleSelect = (value: string) => {
  console.log('选择用户:', value)
}

const searchUsers = async (keyword: string) => {
  return [
    { id: '1', name: '张三', email: 'zhang@example.com' },
    { id: '2', name: '李四', email: 'li@example.com' }
  ]
}
</script>
```

### 2. 虚拟滚动

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="largeOptions"
    :virtual-list-props="{ height: 200 }"
    placeholder="大数据量"
  />
</template>

<script setup lang="ts">
const value = ref('')
const largeOptions = ref(
  Array.from({ length: 10000 }, (_, i) => `选项 ${i + 1}`)
)
</script>
```

### 3. 表单集成

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="city" label="城市">
      <a-auto-complete
        v-model="form.city"
        :data="cities"
        placeholder="请输入城市"
        allow-clear
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({ city: '' })
const rules = {
  city: [{ required: true, message: '请选择城市' }]
}
const cities = ref(['北京', '上海', '广州', '深圳'])
</script>
```

### 4. 输入联想

```vue
<template>
  <a-auto-complete
    v-model="value"
    :data="suggestions"
    placeholder="输入邮箱前缀"
    @input="handleInput"
  >
    <template #option="{ data }">
      <span>{{ data.label }}</span>
    </template>
  </a-auto-complete>
</template>

<script setup lang="ts">
const value = ref('')
const suggestions = ref([])

const emailDomains = ['@gmail.com', '@qq.com', '@163.com', '@outlook.com']

const handleInput = (inputValue: string) => {
  if (!inputValue.includes('@')) {
    suggestions.value = emailDomains.map(domain => ({
      value: inputValue.split('@')[0] + domain,
      label: inputValue.split('@')[0] + domain
    }))
  } else {
    suggestions.value = []
  }
}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| v-model | 绑定值 | `string` | `-` |
| data | 选项数据 | `(string \| number \| SelectOptionData \| SelectOptionGroup)[]` | `[]` |
| disabled | 是否禁用 | `boolean` | `false` |
| allow-clear | 允许清除 | `boolean` | `false` |
| strict | 严格匹配 | `boolean` | `false` |
| filter-option | 过滤函数 | `FilterOption \| false` | `true` |
| trigger-props | 触发器属性 | `TriggerProps` | `-` |
| virtual-list-props | 虚拟列表属性 | `VirtualListProps` | `-` |
| popup-container | 弹出容器 | `string \| HTMLElement` | `-` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 值变化时触发 | `value: string` |
| select | 选择选项时触发 | `value: string` |
| search | 搜索时触发 | `value: string` |
| clear | 清除时触发 | `ev: Event` |
| dropdown-scroll | 下拉滚动时触发 | `ev: Event` |
| dropdown-reach-bottom | 下拉触底时触发 | `ev: Event` |

### Methods

| 方法名 | 说明 |
|--------|------|
| focus | 聚焦 |
| blur | 失焦 |

### Slots

| 插槽名 | 说明 |
|--------|------|
| option | 选项内容 |

## 相关资源

- [官方文档](https://arco.design/vue/component/auto-complete)
