# Cascader 级联选择

级联选择器。

## 何时使用

- 需要从一组相关联的数据集合进行选择，例如省市区，公司层级，事物分类等。
- 由于是从一组相关联的数据里进行选择，因此级联选择在一定程度上节约了界面空间。

## 代码示例

### 基础用法

基础级联选择。

```vue
<script setup lang="ts">
const options = [
  {
    value: 'beijing',
    label: '北京',
    children: [
      {
        value: 'chaoyang',
        label: '朝阳区',
        children: [
          { value: 'sanlitun', label: '三里屯' },
          { value: 'guomao', label: '国贸' },
        ],
      },
      {
        value: 'haidian',
        label: '海淀区',
        children: [
          { value: 'zhongguancun', label: '中关村' },
        ],
      },
    ],
  },
  {
    value: 'shanghai',
    label: '上海',
    children: [
      {
        value: 'pudong',
        label: '浦东新区',
      },
    ],
  },
]

const value = $ref([])
</script>

<template>
  <a-cascader v-model="value" :options="options" placeholder="请选择地区" style="width: 300px" />
</template>
```

### 禁用

禁用状态。

```vue
<script setup lang="ts">
const options = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2', disabled: true },
  { value: '3', label: '选项 3' },
]

const value = $ref([])
</script>

<template>
  <a-cascader v-model="value" :options="options" disabled style="width: 300px" />
</template>
```

### 可清空

可清空已选项。

```vue
<script setup lang="ts">
const options = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

const value = $ref(['1'])
</script>

<template>
  <a-cascader v-model="value" :options="options" allow-clear style="width: 300px" />
</template>
```

### 搜索

可搜索选项。

```vue
<script setup lang="ts">
const options = [
  {
    value: 'beijing',
    label: '北京',
    children: [
      { value: 'chaoyang', label: '朝阳区' },
      { value: 'haidian', label: '海淀区' },
    ],
  },
  {
    value: 'shanghai',
    label: '上海',
    children: [
      { value: 'pudong', label: '浦东新区' },
    ],
  },
]

const value = $ref([])
</script>

<template>
  <a-cascader v-model="value" :options="options" allow-search style="width: 300px" />
</template>
```

### 多选

多选模式。

```vue
<script setup lang="ts">
const options = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
  { value: '3', label: '选项 3' },
]

const value = $ref([])
</script>

<template>
  <a-cascader v-model="value" :options="options" multiple style="width: 300px" />
</template>
```

### 自定义字段名

自定义字段名。

```vue
<script setup lang="ts">
const options = [
  {
    id: 'beijing',
    name: '北京',
    subs: [
      { id: 'chaoyang', name: '朝阳区' },
    ],
  },
]

const value = $ref([])

const fieldNames = {
  value: 'id',
  label: 'name',
  children: 'subs',
}
</script>

<template>
  <a-cascader
    v-model="value"
    :options="options"
    :field-names="fieldNames"
    style="width: 300px"
  />
</template>
```

### 异步加载

异步加载数据。

```vue
<script setup lang="ts">
const options = $ref([
  { value: 'beijing', label: '北京' },
  { value: 'shanghai', label: '上海' },
])

async function loadData(option: any) {
  return new Promise((resolve) => {
    setTimeout(() => {
      option.children = [
        { value: `${option.value}-1`, label: `${option.label} - 1` },
        { value: `${option.value}-2`, label: `${option.label} - 2` },
      ]
      resolve(true)
    }, 1000)
  })
}

const value = $ref([])
</script>

<template>
  <a-cascader
    v-model="value"
    :options="options"
    :load-more="loadData"
    style="width: 300px"
  />
</template>
```

## API

### Cascader Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `string[] \| string[][]` | `-` |
| options | 选项数据 | `CascaderOption[]` | `[]` |
| disabled | 是否禁用 | `boolean` | `false` |
| multiple | 是否多选 | `boolean` | `false` |
| allow-clear | 是否允许清空 | `boolean` | `false` |
| allow-search | 是否允许搜索 | `boolean` | `false` |
| placeholder | 输入提示 | `string` | `-` |
| size | 选择器尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |
| max-tag-count | 最多显示的标签数量 | `number` | `-` |
| field-names | 自定义字段名 | `{ value?: string; label?: string; children?: string; disabled?: string }` | `-` |
| expand-trigger | 次级菜单的展开方式 | `'click' \| 'hover'` | `'click'` |
| check-strictly | 父子节点是否关联 | `boolean` | `false` |
| load-more | 异步加载数据 | `(option: CascaderOption) => Promise<void>` | `-` |
| format-label | 格式化显示内容 | `(options: CascaderOption[]) => string` | `-` |
| fallback | 未命中时的显示 | `string \| VNode` | `-` |
| show-extra-options | 是否显示扩展选项 | `boolean` | `true` |
| virtual-list-props | 虚拟列表属性 | `object` | `-` |

### Cascader Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 值发生改变时触发 | value: `string[] \| string[][]` |
| clear | 点击清除按钮时触发 | - |
| search | 搜索时触发 | value: `string` |

### CascaderOption

```typescript
interface CascaderOption {
  value: string
  label: string
  disabled?: boolean
  children?: CascaderOption[]
  isLeaf?: boolean
}
```

## 最佳实践

### 1. 地区选择

```vue
<script setup lang="ts">
const regions = [
  {
    value: 'beijing',
    label: '北京市',
    children: [
      {
        value: 'haidian',
        label: '海淀区',
        children: [
          { value: 'zhongguancun', label: '中关村街道' },
        ],
      },
      {
        value: 'chaoyang',
        label: '朝阳区',
        children: [
          { value: 'sanlitun', label: '三里屯街道' },
        ],
      },
    ],
  },
  {
    value: 'shanghai',
    label: '上海市',
    children: [
      {
        value: 'pudong',
        label: '浦东新区',
      },
    ],
  },
]

const selectedRegion = $ref([])

function formatLabel(options: any[]) {
  return options.map(o => o.label).join(' / ')
}
</script>

<template>
  <a-form-item label="选择地区">
    <a-cascader
      v-model="selectedRegion"
      :options="regions"
      :format-label="formatLabel"
      placeholder="请选择省市区"
      allow-clear
      allow-search
      style="width: 100%"
    />
  </a-form-item>
</template>
```

### 2. 分类选择

```vue
<script setup lang="ts">
const categories = [
  {
    value: 'electronics',
    label: '电子产品',
    children: [
      {
        value: 'phone',
        label: '手机',
        children: [
          { value: 'iphone', label: 'iPhone' },
          { value: 'android', label: 'Android' },
        ],
      },
      {
        value: 'computer',
        label: '电脑',
      },
    ],
  },
  {
    value: 'clothing',
    label: '服装',
    children: [
      { value: 'men', label: '男装' },
      { value: 'women', label: '女装' },
    ],
  },
]

const selectedCategory = $ref([])
</script>

<template>
  <a-form-item label="商品分类">
    <a-cascader
      v-model="selectedCategory"
      :options="categories"
      placeholder="请选择分类"
      style="width: 100%"
    />
  </a-form-item>
</template>
```

### 3. 多选分类

```vue
<script setup lang="ts">
const categories = [
  { value: '1', label: '分类 1' },
  { value: '2', label: '分类 2' },
  { value: '3', label: '分类 3' },
]

const selectedCategories = $ref([])
</script>

<template>
  <a-form-item label="选择标签">
    <a-cascader
      v-model="selectedCategories"
      :options="categories"
      multiple
      placeholder="请选择标签"
      :max-tag-count="3"
      style="width: 100%"
    />
  </a-form-item>
</template>
```

## 常见问题

### 1. 如何获取选中节点的完整路径？

```vue
<script setup lang="ts">
const value = $ref([])

function handleChange(value: string[]) {
  console.log('选中路径:', value)
}
</script>

<template>
  <a-cascader v-model="value" :options="options" @change="handleChange" />
</template>
```

### 2. 如何只选择最后一级？

默认行为就是只返回最后一级的值。

### 3. 如何自定义显示格式？

使用 `format-label`：

```vue
<script setup lang="ts">
function formatLabel(options: any[]) {
  return options.map(o => o.label).join(' > ')
}
</script>

<template>
  <a-cascader :format-label="formatLabel" />
</template>
```

### 4. 如何异步加载子节点？

使用 `load-more`：

```vue
<script setup lang="ts">
async function loadData(option: any) {
  const children = await fetchChildren(option.value)
  option.children = children
}

const options = $ref([
  { value: '1', label: '选项 1', isLeaf: false },
])
</script>

<template>
  <a-cascader :options="options" :load-more="loadData" />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  region: [],
  category: [],
})

const regions = [
  { value: 'beijing', label: '北京' },
  { value: 'shanghai', label: '上海' },
]

const categories = [
  { value: '1', label: '分类 1' },
  { value: '2', label: '分类 2' },
]
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="地区">
      <a-cascader v-model="form.region" :options="regions" />
    </a-form-item>
    <a-form-item label="分类">
      <a-cascader v-model="form.category" :options="categories" />
    </a-form-item>
  </a-form>
</template>
```

### 配合搜索使用

```vue
<script setup lang="ts">
const options = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

const value = $ref([])
const searchValue = $ref('')
</script>

<template>
  <a-space direction="vertical" fill style="width: 100%">
    <a-input v-model="searchValue" placeholder="搜索" allow-clear>
      <template #prefix><i class="icon-park-outline:search" /></template>
    </a-input>
    <a-cascader
      v-model="value"
      :options="options"
      allow-search
      :input-value="searchValue"
    />
  </a-space>
</template>
```
