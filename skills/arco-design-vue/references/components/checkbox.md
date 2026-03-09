# Checkbox 复选框组件

Checkbox 是常用的多选组件，用于在一组选项中选择多个值。

## 目录

- [基础用法](#基础用法)
- [复选框组](#复选框组)
- [全选功能](#全选功能)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单复选框

```vue
<template>
  <a-checkbox v-model="checked">复选框</a-checkbox>
</template>

<script setup lang="ts">
const checked = ref(false)
</script>
```

### 禁用状态

```vue
<template>
  <a-space>
    <a-checkbox v-model="checked1" disabled>禁用未选中</a-checkbox>
    <a-checkbox v-model="checked2" disabled>禁用已选中</a-checkbox>
  </a-space>
</template>

<script setup lang="ts">
const checked1 = ref(false)
const checked2 = ref(true)
</script>
```

### 不确定状态

```vue
<template>
  <a-checkbox v-model="checked" :indeterminate="indeterminate">
    不确定状态
  </a-checkbox>
</template>

<script setup lang="ts">
const checked = ref(false)
const indeterminate = ref(true)
</script>
```

## 复选框组

### 基础复选框组

```vue
<template>
  <a-checkbox-group v-model="values">
    <a-checkbox value="apple">苹果</a-checkbox>
    <a-checkbox value="orange">橙子</a-checkbox>
    <a-checkbox value="banana">香蕉</a-checkbox>
  </a-checkbox-group>
</template>

<script setup lang="ts">
const values = ref(['apple'])
</script>
```

### 使用 options 属性

```vue
<template>
  <a-checkbox-group v-model="values" :options="options" />
</template>

<script setup lang="ts">
const values = ref(['apple'])

const options = [
  { value: 'apple', label: '苹果' },
  { value: 'orange', label: '橙子' },
  { value: 'banana', label: '香蕉' }
]
</script>
```

### 复选框组方向

```vue
<template>
  <a-space direction="vertical">
    <!-- 水平方向 -->
    <a-checkbox-group v-model="values1" direction="horizontal">
      <a-checkbox value="1">选项1</a-checkbox>
      <a-checkbox value="2">选项2</a-checkbox>
      <a-checkbox value="3">选项3</a-checkbox>
    </a-checkbox-group>
    
    <!-- 垂直方向 -->
    <a-checkbox-group v-model="values2" direction="vertical">
      <a-checkbox value="1">选项1</a-checkbox>
      <a-checkbox value="2">选项2</a-checkbox>
      <a-checkbox value="3">选项3</a-checkbox>
    </a-checkbox-group>
  </a-space>
</template>
```

### 限制选择数量

```vue
<template>
  <a-checkbox-group v-model="values" :max="2">
    <a-checkbox value="apple">苹果</a-checkbox>
    <a-checkbox value="orange">橙子</a-checkbox>
    <a-checkbox value="banana">香蕉</a-checkbox>
    <a-checkbox value="grape">葡萄</a-checkbox>
  </a-checkbox-group>
  <p>最多选择2项，已选择: {{ values.length }} 项</p>
</template>

<script setup lang="ts">
const values = ref([])
</script>
```

## 全选功能

### 基础全选

```vue
<template>
  <div>
    <a-checkbox 
      v-model="allChecked"
      :indeterminate="indeterminate"
      @change="handleCheckAll"
    >
      全选
    </a-checkbox>
    <a-divider />
    <a-checkbox-group v-model="checkedList" @change="handleCheckedChange">
      <a-checkbox v-for="item in options" :key="item" :value="item">
        {{ item }}
      </a-checkbox>
    </a-checkbox-group>
  </div>
</template>

<script setup lang="ts">
const options = ['Apple', 'Pear', 'Orange']
const checkedList = ref(['Apple', 'Pear'])
const allChecked = ref(false)
const indeterminate = ref(true)

const handleCheckAll = (checked: boolean) => {
  checkedList.value = checked ? [...options] : []
  indeterminate.value = false
}

const handleCheckedChange = (values: string[]) => {
  allChecked.value = values.length === options.length
  indeterminate.value = values.length > 0 && values.length < options.length
}
</script>
```

### 表格全选

```vue
<template>
  <div>
    <a-checkbox 
      v-model="allChecked"
      :indeterminate="indeterminate"
      @change="handleCheckAll"
    >
      全选 ({{ selectedRows.length }} / {{ data.length }})
    </a-checkbox>
    <a-divider />
    <a-list :data="data">
      <template #item="{ item }">
        <a-list-item>
          <a-checkbox 
            :model-value="selectedRows.includes(item.id)"
            @change="(checked) => handleItemCheck(item.id, checked)"
          >
            {{ item.name }}
          </a-checkbox>
        </a-list-item>
      </template>
    </a-list>
  </div>
</template>

<script setup lang="ts">
const data = [
  { id: 1, name: '项目1' },
  { id: 2, name: '项目2' },
  { id: 3, name: '项目3' }
]

const selectedRows = ref<number[]>([])
const allChecked = ref(false)
const indeterminate = ref(false)

const handleCheckAll = (checked: boolean) => {
  selectedRows.value = checked ? data.map(item => item.id) : []
  indeterminate.value = false
}

const handleItemCheck = (id: number, checked: boolean) => {
  if (checked) {
    selectedRows.value.push(id)
  } else {
    const index = selectedRows.value.indexOf(id)
    if (index > -1) {
      selectedRows.value.splice(index, 1)
    }
  }
  
  allChecked.value = selectedRows.value.length === data.length
  indeterminate.value = selectedRows.value.length > 0 && selectedRows.value.length < data.length
}
</script>
```

## 最佳实践

### 1. 表单中的复选框

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="hobbies" label="爱好">
      <a-checkbox-group v-model="form.hobbies">
        <a-checkbox value="reading">阅读</a-checkbox>
        <a-checkbox value="music">音乐</a-checkbox>
        <a-checkbox value="sports">运动</a-checkbox>
        <a-checkbox value="travel">旅行</a-checkbox>
      </a-checkbox-group>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  hobbies: []
})
</script>
```

### 2. 协议同意

```vue
<template>
  <div>
    <a-checkbox v-model="agreed">
      我已阅读并同意<a-link>用户协议</a-link>和<a-link>隐私政策</a-link>
    </a-checkbox>
    <a-button 
      type="primary" 
      :disabled="!agreed"
      style="margin-top: 16px"
    >
      下一步
    </a-button>
  </div>
</template>

<script setup lang="ts">
const agreed = ref(false)
</script>
```

### 3. 权限选择

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="权限设置">
      <a-space direction="vertical">
        <div v-for="group in permissionGroups" :key="group.name">
          <div style="font-weight: bold; margin-bottom: 8px">{{ group.label }}</div>
          <a-checkbox-group v-model="form.permissions[group.name]">
            <a-checkbox 
              v-for="permission in group.permissions" 
              :key="permission.value"
              :value="permission.value"
            >
              {{ permission.label }}
            </a-checkbox>
          </a-checkbox-group>
        </div>
      </a-space>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const permissionGroups = [
  {
    name: 'user',
    label: '用户管理',
    permissions: [
      { value: 'user:read', label: '查看' },
      { value: 'user:create', label: '创建' },
      { value: 'user:update', label: '编辑' },
      { value: 'user:delete', label: '删除' }
    ]
  },
  {
    name: 'role',
    label: '角色管理',
    permissions: [
      { value: 'role:read', label: '查看' },
      { value: 'role:create', label: '创建' },
      { value: 'role:update', label: '编辑' },
      { value: 'role:delete', label: '删除' }
    ]
  }
]

const form = reactive({
  permissions: {
    user: [],
    role: []
  }
})
</script>
```

### 4. 动态复选框

```vue
<template>
  <div>
    <a-input 
      v-model="newOption"
      placeholder="输入新选项"
      @press-enter="addOption"
    >
      <template #append>
        <a-button @click="addOption">添加</a-button>
      </template>
    </a-input>
    <a-checkbox-group v-model="selectedOptions" style="margin-top: 16px">
      <a-checkbox 
        v-for="option in options" 
        :key="option"
        :value="option"
      >
        {{ option }}
      </a-checkbox>
    </a-checkbox-group>
  </div>
</template>

<script setup lang="ts">
const newOption = ref('')
const options = ref(['选项1', '选项2', '选项3'])
const selectedOptions = ref([])

const addOption = () => {
  if (newOption.value && !options.value.includes(newOption.value)) {
    options.value.push(newOption.value)
    newOption.value = ''
  }
}
</script>
```

## 常见问题

### 1. 复选框组值类型错误

**问题**: 复选框组 v-model 类型不匹配

**解决**: 使用数组类型

```vue
<script setup lang="ts">
// ❌ 错误：使用字符串
const values = ref('')

// ✅ 正确：使用数组
const values = ref<string[]>([])
</script>

<template>
  <a-checkbox-group v-model="values" />
</template>
```

### 2. 复选框值绑定问题

**问题**: 复选框值不更新

**解决**: 检查 value 属性

```vue
<template>
  <!-- ❌ 错误：没有 value -->
  <a-checkbox v-model="checked">选项</a-checkbox>
  
  <!-- ✅ 正确：有 value -->
  <a-checkbox v-model="checked" value="option1">选项</a-checkbox>
</template>
```

### 3. 全选状态不同步

**问题**: 全选按钮状态与实际不一致

**解决**: 使用计算属性

```vue
<script setup lang="ts">
const checkedList = ref(['Apple'])
const options = ['Apple', 'Pear', 'Orange']

const allChecked = computed(() => {
  return checkedList.value.length === options.length
})

const indeterminate = computed(() => {
  const len = checkedList.value.length
  return len > 0 && len < options.length
})
</script>
```

### 4. 禁用单个选项

**问题**: 复选框组中禁用单个选项

**解决**: 使用 disabled 属性

```vue
<template>
  <a-checkbox-group v-model="values">
    <a-checkbox value="1">选项1</a-checkbox>
    <a-checkbox value="2" disabled>选项2（禁用）</a-checkbox>
    <a-checkbox value="3">选项3</a-checkbox>
  </a-checkbox-group>
</template>
```

## 完整示例

```vue
<template>
  <div class="checkbox-demo">
    <!-- 简单复选框 -->
    <a-card title="简单复选框" style="margin-bottom: 16px">
      <a-checkbox v-model="checked">复选框</a-checkbox>
      <p>状态: {{ checked }}</p>
    </a-card>
    
    <!-- 复选框组 -->
    <a-card title="复选框组" style="margin-bottom: 16px">
      <a-checkbox-group v-model="selectedFruits">
        <a-checkbox value="apple">苹果</a-checkbox>
        <a-checkbox value="orange">橙子</a-checkbox>
        <a-checkbox value="banana">香蕉</a-checkbox>
        <a-checkbox value="grape">葡萄</a-checkbox>
      </a-checkbox-group>
      <p>已选: {{ selectedFruits.join(', ') }}</p>
    </a-card>
    
    <!-- 全选功能 -->
    <a-card title="全选功能" style="margin-bottom: 16px">
      <a-checkbox 
        v-model="allChecked"
        :indeterminate="indeterminate"
        @change="handleCheckAll"
      >
        全选
      </a-checkbox>
      <a-divider />
      <a-checkbox-group v-model="checkedList" @change="handleCheckedChange">
        <a-checkbox v-for="item in cities" :key="item" :value="item">
          {{ item }}
        </a-checkbox>
      </a-checkbox-group>
      <p>已选: {{ checkedList.length }} 个城市</p>
    </a-card>
    
    <!-- 权限设置 -->
    <a-card title="权限设置">
      <a-space direction="vertical" fill>
        <div v-for="group in permissionGroups" :key="group.name">
          <div style="font-weight: bold; margin-bottom: 8px">{{ group.label }}</div>
          <a-checkbox-group v-model="form.permissions[group.name]">
            <a-checkbox 
              v-for="permission in group.permissions" 
              :key="permission.value"
              :value="permission.value"
            >
              {{ permission.label }}
            </a-checkbox>
          </a-checkbox-group>
        </div>
      </a-space>
      <a-divider />
      <a-button type="primary" @click="handleSubmit">保存权限</a-button>
    </a-card>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const checked = ref(false)
const selectedFruits = ref(['apple'])

// 全选功能
const cities = ['北京', '上海', '广州', '深圳', '杭州']
const checkedList = ref(['北京', '上海'])
const allChecked = ref(false)
const indeterminate = ref(true)

const handleCheckAll = (checked: boolean) => {
  checkedList.value = checked ? [...cities] : []
  indeterminate.value = false
}

const handleCheckedChange = (values: string[]) => {
  allChecked.value = values.length === cities.length
  indeterminate.value = values.length > 0 && values.length < cities.length
}

// 权限设置
const permissionGroups = [
  {
    name: 'user',
    label: '用户管理',
    permissions: [
      { value: 'user:read', label: '查看' },
      { value: 'user:create', label: '创建' },
      { value: 'user:update', label: '编辑' },
      { value: 'user:delete', label: '删除' }
    ]
  },
  {
    name: 'role',
    label: '角色管理',
    permissions: [
      { value: 'role:read', label: '查看' },
      { value: 'role:create', label: '创建' },
      { value: 'role:update', label: '编辑' },
      { value: 'role:delete', label: '删除' }
    ]
  }
]

const form = reactive({
  permissions: {
    user: ['user:read'],
    role: ['role:read']
  }
})

const handleSubmit = () => {
  Message.success('权限保存成功')
  console.log('Permissions:', form.permissions)
}
</script>

<style scoped>
.checkbox-demo {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/checkbox)
- [Checkbox API](https://arco.design/vue/component/checkbox#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/checkbox/interface.d.ts)
