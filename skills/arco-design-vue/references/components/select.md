# Select 选择器组件

Select 是常用的下拉选择组件，用于从选项中选择一个或多个值。

## 目录

- [基础用法](#基础用法)
- [选择器类型](#选择器类型)
- [选项配置](#选项配置)
- [搜索功能](#搜索功能)
- [多选模式](#多选模式)
- [远程搜索](#远程搜索)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单选择器

```vue
<template>
  <a-select v-model="value" placeholder="请选择">
    <a-option value="option1">选项一</a-option>
    <a-option value="option2">选项二</a-option>
    <a-option value="option3">选项三</a-option>
  </a-select>
</template>

<script setup lang="ts">
const value = ref('')
</script>
```

### 使用 options 属性

```vue
<template>
  <a-select 
    v-model="value" 
    :options="options"
    placeholder="请选择"
  />
</template>

<script setup lang="ts">
const value = ref('')

const options = [
  { value: 'beijing', label: '北京' },
  { value: 'shanghai', label: '上海' },
  { value: 'guangzhou', label: '广州' },
  { value: 'shenzhen', label: '深圳' }
]
</script>
```

### 带标签的选择器

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="city" label="城市">
      <a-select v-model="form.city" placeholder="请选择城市">
        <a-option value="beijing">北京</a-option>
        <a-option value="shanghai">上海</a-option>
        <a-option value="guangzhou">广州</a-option>
      </a-select>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  city: ''
})
</script>
```

## 选择器类型

### 不同尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-select size="mini" placeholder="迷你尺寸" />
    <a-select size="small" placeholder="小型尺寸" />
    <a-select size="medium" placeholder="中型尺寸" />
    <a-select size="large" placeholder="大型尺寸" />
  </a-space>
</template>
```

### 不同状态

```vue
<template>
  <a-space direction="vertical">
    <!-- 禁用状态 -->
    <a-select disabled placeholder="禁用状态" />
    
    <!-- 错误状态 -->
    <a-select error placeholder="错误状态" />
    
    <!-- 加载状态 -->
    <a-select loading placeholder="加载中" />
  </a-space>
</template>
```

### 无边框模式

```vue
<template>
  <a-select 
    v-model="value"
    :bordered="false"
    placeholder="无边框"
  />
</template>
```

## 选项配置

### 基础选项

```vue
<template>
  <a-select v-model="value" placeholder="请选择">
    <a-option value="1">选项一</a-option>
    <a-option value="2">选项二</a-option>
    <a-option value="3" disabled>选项三（禁用）</a-option>
  </a-select>
</template>
```

### 分组选项

```vue
<template>
  <a-select v-model="value" placeholder="请选择">
    <a-option-group label="一线城市">
      <a-option value="beijing">北京</a-option>
      <a-option value="shanghai">上海</a-option>
    </a-option-group>
    <a-option-group label="二线城市">
      <a-option value="hangzhou">杭州</a-option>
      <a-option value="nanjing">南京</a-option>
    </a-option-group>
  </a-select>
</template>
```

### 自定义选项内容

```vue
<template>
  <a-select v-model="value" placeholder="请选择">
    <a-option value="wechat">
      <icon-wechat /> 微信
    </a-option>
    <a-option value="alipay">
      <icon-alipay /> 支付宝
    </a-option>
    <a-option value="qq">
      <icon-qq /> QQ
    </a-option>
  </a-select>
</template>
```

### 使用 fieldNames

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :field-names="fieldNames"
    placeholder="请选择"
  />
</template>

<script setup lang="ts">
const value = ref('')

const options = [
  { id: 1, name: '北京' },
  { id: 2, name: '上海' },
  { id: 3, name: '广州' }
]

const fieldNames = {
  value: 'id',
  label: 'name'
}
</script>
```

## 搜索功能

### 基础搜索

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    allow-search
    placeholder="请输入搜索"
  />
</template>

<script setup lang="ts">
const value = ref('')

const options = [
  { value: 'beijing', label: '北京' },
  { value: 'shanghai', label: '上海' },
  { value: 'guangzhou', label: '广州' },
  { value: 'shenzhen', label: '深圳' }
]
</script>
```

### 自定义过滤

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :filter-option="filterOption"
    allow-search
    placeholder="请输入搜索"
  />
</template>

<script setup lang="ts">
const value = ref('')

const options = [
  { value: 'beijing', label: '北京' },
  { value: 'shanghai', label: '上海' },
  { value: 'guangzhou', label: '广州' }
]

const filterOption = (inputValue: string, option: any) => {
  return option.label.toLowerCase().includes(inputValue.toLowerCase())
}
</script>
```

### 保留输入值

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :allow-search="{ retainInputValue: true }"
    placeholder="保留输入值"
  />
</template>
```

## 多选模式

### 基础多选

```vue
<template>
  <a-select 
    v-model="values"
    :options="options"
    multiple
    placeholder="请选择多个"
  />
</template>

<script setup lang="ts">
const values = ref([])

const options = [
  { value: 'red', label: '红色' },
  { value: 'green', label: '绿色' },
  { value: 'blue', label: '蓝色' },
  { value: 'yellow', label: '黄色' }
]
</script>
```

### 限制标签数量

```vue
<template>
  <a-select 
    v-model="values"
    :options="options"
    :max-tag-count="2"
    multiple
    placeholder="最多显示2个标签"
  />
</template>
```

### 限制选择数量

```vue
<template>
  <a-select 
    v-model="values"
    :options="options"
    :limit="3"
    multiple
    placeholder="最多选择3个"
  />
</template>
```

### 使用标签属性

```vue
<template>
  <a-select 
    v-model="values"
    :options="options"
    multiple
    placeholder="请选择"
  />
</template>

<script setup lang="ts">
const values = ref([])

const options = [
  { 
    value: 'red', 
    label: '红色',
    tagProps: { color: 'red' }
  },
  { 
    value: 'green', 
    label: '绿色',
    tagProps: { color: 'green' }
  },
  { 
    value: 'blue', 
    label: '蓝色',
    tagProps: { color: 'blue' }
  }
]
</script>
```

## 远程搜索

### 基础远程搜索

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :loading="loading"
    allow-search
    @search="handleSearch"
    placeholder="请输入关键词搜索"
  />
</template>

<script setup lang="ts">
const value = ref('')
const loading = ref(false)
const options = ref([])

const handleSearch = debounce(async (value: string) => {
  if (!value) {
    options.value = []
    return
  }
  
  loading.value = true
  try {
    const result = await searchAPI(value)
    options.value = result.map(item => ({
      value: item.id,
      label: item.name
    }))
  } finally {
    loading.value = false
  }
}, 300)
</script>
```

### 延迟搜索

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :loading="loading"
    :search-delay="500"
    allow-search
    @search="handleSearch"
    placeholder="延迟搜索"
  />
</template>

<script setup lang="ts">
const handleSearch = async (value: string) => {
  // search-delay 会自动延迟触发
  const result = await searchAPI(value)
  options.value = result
}
</script>
```

## 最佳实践

### 1. 可清除

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    allow-clear
    placeholder="可以清除"
  />
</template>
```

### 2. 创建新选项

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    allow-create
    allow-search
    placeholder="可以创建新选项"
  />
</template>
```

### 3. 虚拟滚动

```vue
<template>
  <a-select 
    v-model="value"
    :options="largeOptions"
    :virtual-list-props="{ height: 200 }"
    placeholder="大量数据虚拟滚动"
  />
</template>

<script setup lang="ts">
const largeOptions = Array.from({ length: 10000 }, (_, i) => ({
  value: `option-${i}`,
  label: `选项 ${i + 1}`
}))
</script>
```

### 4. 表单验证

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="city" label="城市">
      <a-select 
        v-model="form.city"
        :options="options"
        placeholder="请选择城市"
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({ city: '' })
const rules = {
  city: [
    { required: true, message: '请选择城市' }
  ]
}
</script>
```

### 5. 联动选择

```vue
<template>
  <a-space>
    <a-select 
      v-model="province"
      :options="provinces"
      placeholder="省份"
      @change="handleProvinceChange"
    />
    <a-select 
      v-model="city"
      :options="cities"
      placeholder="城市"
    />
  </a-space>
</template>

<script setup lang="ts">
const province = ref('')
const city = ref('')
const cities = ref([])

const provinces = [
  { value: 'guangdong', label: '广东' },
  { value: 'zhejiang', label: '浙江' }
]

const cityMap = {
  guangdong: [
    { value: 'guangzhou', label: '广州' },
    { value: 'shenzhen', label: '深圳' }
  ],
  zhejiang: [
    { value: 'hangzhou', label: '杭州' },
    { value: 'ningbo', label: '宁波' }
  ]
}

const handleProvinceChange = (value: string) => {
  city.value = ''
  cities.value = cityMap[value] || []
}
</script>
```

### 6. 自定义回退选项

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :fallback-option="fallbackOption"
    placeholder="自定义回退"
  />
</template>

<script setup lang="ts">
const value = ref('unknown')

const options = [
  { value: 'beijing', label: '北京' }
]

const fallbackOption = (value: string) => ({
  value,
  label: `未知选项: ${value}`
})
</script>
```

## 常见问题

### 1. 选择器无法选择

**问题**: 选择选项后值不更新

**解决**: 检查 v-model 绑定

```vue
<script setup lang="ts">
// ❌ 错误：未使用 ref
const value = ''

// ✅ 正确：使用 ref
const value = ref('')
</script>

<template>
  <a-select v-model="value" />
</template>
```

### 2. 选项显示问题

**问题**: 选项显示为 value 而不是 label

**解决**: 检查 fieldNames 配置

```vue
<template>
  <a-select 
    v-model="value"
    :options="options"
    :field-names="{ value: 'id', label: 'name' }"
  />
</template>
```

### 3. 多选值类型错误

**问题**: 多选模式下 v-model 类型不匹配

**解决**: 使用数组类型

```vue
<script setup lang="ts">
// ❌ 错误：多选使用字符串
const values = ref('')

// ✅ 正确：多选使用数组
const values = ref<string[]>([])
</script>

<template>
  <a-select v-model="values" multiple />
</template>
```

### 4. 远程搜索不触发

**问题**: 输入后搜索不触发

**解决**: 检查 allow-search 和 @search

```vue
<template>
  <!-- ✅ 必须同时设置 allow-search -->
  <a-select 
    allow-search
    @search="handleSearch"
  />
</template>
```

### 5. 下拉菜单定位问题

**问题**: 下拉菜单被遮挡或定位错误

**解决**: 使用 popupContainer

```vue
<template>
  <a-select 
    v-model="value"
    popup-container="body"
  />
</template>
```

## 完整示例

```vue
<template>
  <div class="select-demo">
    <a-form :model="form" layout="vertical">
      <!-- 简单选择 -->
      <a-form-item field="status" label="状态">
        <a-select 
          v-model="form.status"
          :options="statusOptions"
          placeholder="请选择状态"
          allow-clear
        />
      </a-form-item>
      
      <!-- 多选 -->
      <a-form-item field="tags" label="标签">
        <a-select 
          v-model="form.tags"
          :options="tagOptions"
          multiple
          :max-tag-count="3"
          placeholder="请选择标签"
        />
      </a-form-item>
      
      <!-- 远程搜索 -->
      <a-form-item field="user" label="用户">
        <a-select 
          v-model="form.user"
          :options="userOptions"
          :loading="userLoading"
          allow-search
          @search="handleUserSearch"
          placeholder="请输入用户名搜索"
        />
      </a-form-item>
      
      <!-- 联动选择 -->
      <a-form-item label="地区">
        <a-space>
          <a-select 
            v-model="form.province"
            :options="provinceOptions"
            placeholder="省份"
            style="width: 150px"
            @change="handleProvinceChange"
          />
          <a-select 
            v-model="form.city"
            :options="cityOptions"
            placeholder="城市"
            style="width: 150px"
          />
        </a-space>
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
  status: '',
  tags: [] as string[],
  user: '',
  province: '',
  city: ''
})

// 状态选项
const statusOptions = [
  { value: 'active', label: '启用' },
  { value: 'inactive', label: '禁用' },
  { value: 'pending', label: '待审核' }
]

// 标签选项
const tagOptions = [
  { value: 'frontend', label: '前端' },
  { value: 'backend', label: '后端' },
  { value: 'devops', label: '运维' },
  { value: 'design', label: '设计' }
]

// 用户搜索
const userOptions = ref([])
const userLoading = ref(false)

const handleUserSearch = debounce(async (value: string) => {
  if (!value) return
  
  userLoading.value = true
  try {
    const result = await searchUsers(value)
    userOptions.value = result.map(user => ({
      value: user.id,
      label: user.name
    }))
  } finally {
    userLoading.value = false
  }
}, 300)

// 地区联动
const provinceOptions = [
  { value: 'guangdong', label: '广东' },
  { value: 'zhejiang', label: '浙江' }
]

const cityOptions = ref([])

const cityMap = {
  guangdong: [
    { value: 'guangzhou', label: '广州' },
    { value: 'shenzhen', label: '深圳' }
  ],
  zhejiang: [
    { value: 'hangzhou', label: '杭州' },
    { value: 'ningbo', label: '宁波' }
  ]
}

const handleProvinceChange = (value: string) => {
  form.city = ''
  cityOptions.value = cityMap[value] || []
}

const handleSubmit = () => {
  Message.success('提交成功')
  console.log('Form:', form)
}

const handleReset = () => {
  Object.assign(form, {
    status: '',
    tags: [],
    user: '',
    province: '',
    city: ''
  })
  userOptions.value = []
  cityOptions.value = []
}
</script>

<style scoped>
.select-demo {
  max-width: 600px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/select)
- [Select API](https://arco.design/vue/component/select#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/select/interface.d.ts)
