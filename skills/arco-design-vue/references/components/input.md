# Input 输入框组件

Input 是最基础的数据输入组件，用于文本输入。

## 目录

- [基础用法](#基础用法)
- [输入框类型](#输入框类型)
- [输入框状态](#输入框状态)
- [前缀和后缀](#前缀和后缀)
- [字数统计](#字数统计)
- [密码输入](#密码输入)
- [搜索框](#搜索框)
- [最佳实践](#最佳实践)

## 基础用法

### 简单输入框

```vue
<template>
  <a-input v-model="value" placeholder="请输入内容" />
</template>

<script setup lang="ts">
const value = ref('')
</script>
```

### 带标签的输入框

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" placeholder="请输入姓名" />
    </a-form-item>
    
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" placeholder="请输入邮箱" />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  name: '',
  email: ''
})
</script>
```

## 输入框类型

### 基础类型

```vue
<template>
  <a-space direction="vertical" :size="16">
    <!-- 文本输入 -->
    <a-input v-model="text" placeholder="文本输入" />
    
    <!-- 密码输入 -->
    <a-input-password v-model="password" placeholder="密码输入" />
    
    <!-- 搜索框 -->
    <a-input-search v-model="keyword" placeholder="搜索" />
  </a-space>
</template>
```

### 不同尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-input size="mini" placeholder="迷你尺寸" />
    <a-input size="small" placeholder="小型尺寸" />
    <a-input size="medium" placeholder="中型尺寸" />
    <a-input size="large" placeholder="大型尺寸" />
  </a-space>
</template>
```

## 输入框状态

### 禁用状态

```vue
<template>
  <a-input v-model="value" disabled placeholder="禁用状态" />
</template>
```

### 只读状态

```vue
<template>
  <a-input v-model="value" readonly placeholder="只读状态" />
</template>
```

### 错误状态

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" placeholder="请输入邮箱" />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({ email: '' })
const rules = {
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ]
}
</script>
```

## 前缀和后缀

### 前缀

```vue
<template>
  <a-space direction="vertical">
    <!-- 文字前缀 -->
    <a-input v-model="value" placeholder="请输入">
      <template #prefix>https://</template>
    </a-input>
    
    <!-- 图标前缀 -->
    <a-input v-model="value" placeholder="搜索">
      <template #prefix>
        <icon-search />
      </template>
    </a-input>
  </a-space>
</template>
```

### 后缀

```vue
<template>
  <a-space direction="vertical">
    <!-- 文字后缀 -->
    <a-input v-model="value" placeholder="请输入">
      <template #suffix>.com</template>
    </a-input>
    
    <!-- 图标后缀 -->
    <a-input v-model="value" placeholder="请输入金额">
      <template #suffix>元</template>
    </a-input>
  </a-space>
</template>
```

### 前置和后置标签

```vue
<template>
  <a-space direction="vertical">
    <!-- 前置标签 -->
    <a-input v-model="value" placeholder="请输入">
      <template #prepend>http://</template>
    </a-input>
    
    <!-- 后置标签 -->
    <a-input v-model="value" placeholder="请输入">
      <template #append>.com</template>
    </a-input>
    
    <!-- 前后置标签 -->
    <a-input v-model="value" placeholder="请输入">
      <template #prepend>http://</template>
      <template #append>.com</template>
    </a-input>
  </a-space>
</template>
```

## 字数统计

### 显示字数

```vue
<template>
  <a-input 
    v-model="value" 
    :max-length="20"
    show-word-limit
    placeholder="最多输入20个字符"
  />
</template>
```

### 字数限制

```vue
<template>
  <a-input 
    v-model="value" 
    :max-length="100"
    placeholder="最多输入100个字符"
  />
</template>

<script setup lang="ts">
const value = ref('')
</script>
```

## 密码输入

### 密码框

```vue
<template>
  <a-input-password 
    v-model="password" 
    placeholder="请输入密码"
  />
</template>

<script setup lang="ts">
const password = ref('')
</script>
```

### 密码框属性

```vue
<template>
  <a-input-password
    v-model="password"
    placeholder="请输入密码"
    :invisible-button="false"
  />
</template>
```

## 搜索框

### 基础搜索框

```vue
<template>
  <a-input-search 
    v-model="keyword" 
    placeholder="搜索"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
const keyword = ref('')

const handleSearch = (value: string) => {
  console.log('搜索:', value)
}
</script>
```

### 带按钮的搜索框

```vue
<template>
  <a-input-search 
    v-model="keyword" 
    placeholder="搜索"
    search-button
    @search="handleSearch"
  />
</template>
```

### 搜索框尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-input-search size="small" placeholder="小型搜索框" />
    <a-input-search size="medium" placeholder="中型搜索框" />
    <a-input-search size="large" placeholder="大型搜索框" />
  </a-space>
</template>
```

## 最佳实践

### 1. 清除按钮

```vue
<template>
  <a-input 
    v-model="value" 
    allow-clear
    placeholder="可以清除"
  />
</template>
```

### 2. 自动聚焦

```vue
<template>
  <a-input 
    v-model="value" 
    autofocus
    placeholder="自动聚焦"
  />
</template>
```

### 3. 输入验证

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="phone" label="手机号">
      <a-input 
        v-model="form.phone" 
        placeholder="请输入手机号"
        :max-length="11"
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({ phone: '' })
const rules = {
  phone: [
    { required: true, message: '请输入手机号' },
    { pattern: /^1[3-9]\d{9}$/, message: '手机号格式不正确' }
  ]
}
</script>
```

### 4. 实时搜索

```vue
<template>
  <a-input-search 
    v-model="keyword"
    placeholder="实时搜索"
    @input="handleInput"
    @search="handleSearch"
  />
</template>

<script setup lang="ts">
import { debounce } from 'radashi'

const keyword = ref('')

// 防抖搜索
const handleInput = debounce((value: string) => {
  console.log('实时搜索:', value)
}, 300)

const handleSearch = (value: string) => {
  console.log('搜索:', value)
}
</script>
```

### 5. 表单重置

```vue
<template>
  <a-form ref="formRef" :model="form">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" allow-clear />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
      <a-button @click="handleReset">重置</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const form = reactive({ name: '' })

const handleReset = () => {
  formRef.value?.resetFields()
}
</script>
```

## 常见问题

### 1. 输入框无法输入

**问题**: 输入框无法输入或输入后不显示

**解决**: 检查 v-model 绑定

```vue
<script setup lang="ts">
// ❌ 错误：未使用 ref
const value = ''

// ✅ 正确：使用 ref
const value = ref('')
</script>

<template>
  <a-input v-model="value" />
</template>
```

### 2. 字数统计不准确

**问题**: 字数统计显示不正确

**解决**: 使用 `max-length` 属性

```vue
<template>
  <!-- ✅ 正确：显示字数限制 -->
  <a-input 
    v-model="value" 
    :max-length="20"
    show-word-limit
  />
</template>
```

### 3. 输入框宽度问题

**问题**: 输入框宽度不符合预期

**解决**: 使用 style 或 class 设置宽度

```vue
<template>
  <!-- ✅ 固定宽度 -->
  <a-input style="width: 300px" />
  
  <!-- ✅ 100% 宽度 -->
  <a-input style="width: 100%" />
</template>
```

### 4. 密码框自动填充

**问题**: 密码框被浏览器自动填充

**解决**: 使用 `autocomplete` 属性

```vue
<template>
  <a-input-password 
    v-model="password"
    autocomplete="new-password"
  />
</template>
```

## 完整示例

```vue
<template>
  <div class="input-demo">
    <!-- 登录表单 -->
    <a-form 
      ref="formRef"
      :model="loginForm" 
      :rules="loginRules"
      layout="vertical"
      @submit-success="handleLogin"
    >
      <a-form-item field="username" label="用户名">
        <a-input 
          v-model="loginForm.username" 
          placeholder="请输入用户名"
          allow-clear
        >
          <template #prefix>
            <icon-user />
          </template>
        </a-input>
      </a-form-item>
      
      <a-form-item field="password" label="密码">
        <a-input-password 
          v-model="loginForm.password" 
          placeholder="请输入密码"
        >
          <template #prefix>
            <icon-lock />
          </template>
        </a-input-password>
      </a-form-item>
      
      <a-form-item>
        <a-button 
          type="primary" 
          html-type="submit"
          long
          :loading="loading"
        >
          登录
        </a-button>
      </a-form-item>
    </a-form>
  </div>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'
import { Message } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const loading = ref(false)

const loginForm = reactive({
  username: '',
  password: ''
})

const loginRules = {
  username: [
    { required: true, message: '请输入用户名' }
  ],
  password: [
    { required: true, message: '请输入密码' },
    { minLength: 6, message: '密码至少6位' }
  ]
}

const handleLogin = async () => {
  loading.value = true
  try {
    await login(loginForm)
    Message.success('登录成功')
  } catch (error) {
    Message.error('登录失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.input-demo {
  max-width: 400px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/input)
- [Input API](https://arco.design/vue/component/input#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/input/interface.d.ts)
