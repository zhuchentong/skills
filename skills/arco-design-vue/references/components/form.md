# Form 表单组件

Form 是最常用的数据输入组件，用于数据收集和验证。

## 目录

- [基础用法](#基础用法)
- [表单验证](#表单验证)
- [表单布局](#表单布局)
- [动态表单](#动态表单)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单表单

```vue
<template>
  <a-form :model="form" :style="{ width: '600px' }">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" placeholder="请输入姓名" />
    </a-form-item>
    
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" placeholder="请输入邮箱" />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  name: '',
  email: ''
})

const handleSubmit = () => {
  console.log('提交数据', form)
}
</script>
```

### 带验证的表单

```vue
<template>
  <a-form 
    ref="formRef"
    :model="form" 
    :rules="rules"
    @submit-success="handleSubmit"
  >
    <a-form-item field="username" label="用户名">
      <a-input v-model="form.username" placeholder="请输入用户名" />
    </a-form-item>
    
    <a-form-item field="password" label="密码">
      <a-input-password v-model="form.password" placeholder="请输入密码" />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" html-type="submit">登录</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const form = reactive({
  username: '',
  password: ''
})

const rules = {
  username: [
    { required: true, message: '请输入用户名' },
    { minLength: 3, message: '用户名至少 3 个字符' }
  ],
  password: [
    { required: true, message: '请输入密码' },
    { minLength: 6, message: '密码至少 6 位' }
  ]
}

const handleSubmit = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 提交表单
      console.log('提交数据', form)
    }
  } catch (error) {
    console.error('验证失败', error)
  }
}
</script>
```

## 表单验证

### 验证规则

```typescript
interface FormRule {
  required?: boolean              // 是否必填
  message?: string                // 错误消息
  type?: string                   // 类型验证
  length?: number                 // 长度验证
  maxLength?: number              // 最大长度
  minLength?: number              // 最小长度
  min?: number                    // 最小值
  max?: number                    // 最大值
  pattern?: RegExp                // 正则验证
  validator?: (value, callback) => void  // 自定义验证
}
```

### 常用验证规则

```vue
<script setup lang="ts">
const rules = {
  // 必填
  name: [
    { required: true, message: '请输入姓名' }
  ],
  
  // 长度验证
  username: [
    { required: true, message: '请输入用户名' },
    { minLength: 3, message: '用户名至少 3 个字符' },
    { maxLength: 20, message: '用户名最多 20 个字符' }
  ],
  
  // 邮箱验证
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ],
  
  // 手机号验证
  phone: [
    { required: true, message: '请输入手机号' },
    { pattern: /^1[3-9]\d{9}$/, message: '手机号格式不正确' }
  ],
  
  // 数字范围
  age: [
    { required: true, message: '请输入年龄' },
    { type: 'number', min: 1, max: 120, message: '年龄必须在 1-120 之间' }
  ],
  
  // URL 验证
  website: [
    { type: 'url', message: '网址格式不正确' }
  ],
  
  // 自定义验证
  password: [
    { required: true, message: '请输入密码' },
    {
      validator: (value, callback) => {
        if (value.length < 6) {
          callback('密码至少 6 位')
        } else if (!/[A-Z]/.test(value)) {
          callback('密码必须包含大写字母')
        } else if (!/[0-9]/.test(value)) {
          callback('密码必须包含数字')
        } else {
          callback()
        }
      }
    }
  ],
  
  // 确认密码
  confirmPassword: [
    { required: true, message: '请确认密码' },
    {
      validator: (value, callback) => {
        if (value !== form.password) {
          callback('两次密码输入不一致')
        } else {
          callback()
        }
      }
    }
  ]
}
</script>
```

### 手动验证

```vue
<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()

// 验证整个表单
const validateForm = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      console.log('验证通过')
    }
  } catch (error) {
    console.error('验证失败', error)
  }
}

// 验证单个字段
const validateField = async (field: string) => {
  try {
    await formRef.value?.validateField(field)
    console.log('字段验证通过')
  } catch (error) {
    console.error('字段验证失败', error)
  }
}

// 重置表单
const resetForm = () => {
  formRef.value?.resetFields()
}

// 清除验证
const clearValidation = () => {
  formRef.value?.clearValidate()
}

// 设置字段值
const setFieldValue = () => {
  formRef.value?.setFields({
    name: { value: '张三' }
  })
}
</script>
```

## 表单布局

### 水平布局（默认）

```vue
<template>
  <a-form :model="form" layout="horizontal">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
  </a-form>
</template>
```

### 垂直布局

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
  </a-form>
</template>
```

### 行内布局

```vue
<template>
  <a-form :model="form" layout="inline">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
    <a-form-item>
      <a-button type="primary">搜索</a-button>
    </a-form-item>
  </a-form>
</template>
```

### 栅格布局

```vue
<template>
  <a-form 
    :model="form" 
    :label-col-props="{ span: 6 }"
    :wrapper-col-props="{ span: 18 }"
  >
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
    
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" />
    </a-form-item>
  </a-form>
</template>
```

## 动态表单

### 动态添加/删除字段

```vue
<template>
  <a-form :model="form">
    <a-form-item label="联系方式">
      <a-button type="primary" @click="addContact">添加</a-button>
    </a-form-item>
    
    <div v-for="(contact, index) in form.contacts" :key="index">
      <a-form-item 
        :field="`contacts.${index}.type`"
        :label="`联系方式 ${index + 1}`"
      >
        <a-select v-model="contact.type">
          <a-option value="phone">电话</a-option>
          <a-option value="email">邮箱</a-option>
        </a-select>
      </a-form-item>
      
      <a-form-item :field="`contacts.${index}.value`">
        <a-input v-model="contact.value" />
        <a-button 
          type="text" 
          status="danger" 
          @click="removeContact(index)"
        >
          删除
        </a-button>
      </a-form-item>
    </div>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  contacts: [
    { type: 'phone', value: '' }
  ]
})

const addContact = () => {
  form.contacts.push({ type: 'phone', value: '' })
}

const removeContact = (index: number) => {
  form.contacts.splice(index, 1)
}
</script>
```

### 条件显示

```vue
<template>
  <a-form :model="form">
    <a-form-item field="type" label="类型">
      <a-radio-group v-model="form.type">
        <a-radio value="personal">个人</a-radio>
        <a-radio value="company">公司</a-radio>
      </a-radio-group>
    </a-form-item>
    
    <!-- 根据类型显示不同字段 -->
    <template v-if="form.type === 'personal'">
      <a-form-item field="name" label="姓名">
        <a-input v-model="form.name" />
      </a-form-item>
    </template>
    
    <template v-else>
      <a-form-item field="companyName" label="公司名称">
        <a-input v-model="form.companyName" />
      </a-form-item>
      <a-form-item field="creditCode" label="统一社会信用代码">
        <a-input v-model="form.creditCode" />
      </a-form-item>
    </template>
  </a-form>
</template>
```

## 最佳实践

### 1. 使用 TypeScript 类型

```vue
<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

interface FormData {
  name: string
  email: string
  age: number
}

const formRef = ref<FormInstance>()
const form = reactive<FormData>({
  name: '',
  email: '',
  age: 0
})
</script>
```

### 2. 表单重置

```vue
<script setup lang="ts">
// 定义初始值
const initialForm = {
  name: '',
  email: ''
}

const form = reactive({ ...initialForm })

// 重置表单
const resetForm = () => {
  Object.assign(form, initialForm)
  formRef.value?.clearValidate()
}
</script>
```

### 3. 异步验证

```vue
<script setup lang="ts">
const rules = {
  username: [
    { required: true, message: '请输入用户名' },
    {
      validator: async (value, callback) => {
        try {
          const res = await api.checkUsername(value)
          if (res.data.exists) {
            callback('用户名已存在')
          } else {
            callback()
          }
        } catch (error) {
          callback('验证失败')
        }
      }
    }
  ]
}
</script>
```

### 4. 表单分组

```vue
<template>
  <a-form :model="form">
    <!-- 基本信息 -->
    <a-divider>基本信息</a-divider>
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
    
    <!-- 联系方式 -->
    <a-divider>联系方式</a-divider>
    <a-form-item field="phone" label="电话">
      <a-input v-model="form.phone" />
    </a-form-item>
    
    <!-- 其他信息 -->
    <a-divider>其他信息</a-divider>
    <a-form-item field="remark" label="备注">
      <a-textarea v-model="form.remark" />
    </a-form-item>
  </a-form>
</template>
```

### 5. 禁用表单

```vue
<template>
  <a-form :model="form" :disabled="disabled">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
  </a-form>
  
  <a-button @click="disabled = !disabled">
    {{ disabled ? '启用' : '禁用' }}
  </a-button>
</template>

<script setup lang="ts">
const disabled = ref(false)
</script>
```

## 常见问题

### 1. 验证不生效

**问题**: 设置了 rules 但验证不生效

**解决**: 检查以下几点

```vue
<template>
  <a-form :model="form" :rules="rules">
    <!-- ✅ 必须设置 field -->
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
// ✅ rules 结构正确
const rules = {
  name: [
    { required: true, message: '请输入姓名' }
  ]
}

// ✅ 使用 await 等待验证结果
const handleSubmit = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 验证通过
    }
  } catch (error) {
    // 验证失败
  }
}
</script>
```

### 2. 动态验证规则

**问题**: 需要根据条件动态修改验证规则

**解决**: 使用 computed

```vue
<script setup lang="ts">
const formType = ref('personal')

const rules = computed(() => {
  const baseRules = {
    name: [{ required: true, message: '请输入姓名' }]
  }
  
  if (formType.value === 'company') {
    return {
      ...baseRules,
      companyName: [{ required: true, message: '请输入公司名称' }]
    }
  }
  
  return baseRules
})
</script>
```

### 3. 表单数据不更新

**问题**: 修改表单数据但视图不更新

**解决**: 确保使用响应式

```vue
<script setup lang="ts">
// ❌ 错误
const form = {
  name: ''
}

// ✅ 正确
const form = reactive({
  name: ''
})

// 或
const form = ref({
  name: ''
})
</script>
```

### 4. 自定义验证组件

**问题**: 需要验证自定义组件

**解决**: 使用 v-model 和触发验证

```vue
<template>
  <a-form :model="form" :rules="rules" ref="formRef">
    <a-form-item field="tags" label="标签">
      <TagInput v-model="form.tags" @change="handleTagsChange" />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const formRef = ref<FormInstance>()

const handleTagsChange = () => {
  // 手动触发验证
  formRef.value?.validateField('tags')
}
</script>
```

## 完整示例

```vue
<template>
  <a-form
    ref="formRef"
    :model="form"
    :rules="rules"
    :label-col-props="{ span: 6 }"
    :wrapper-col-props="{ span: 18 }"
    @submit-success="handleSubmit"
  >
    <a-divider>基本信息</a-divider>
    
    <a-form-item field="username" label="用户名">
      <a-input v-model="form.username" placeholder="请输入用户名" />
    </a-form-item>
    
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" placeholder="请输入邮箱" />
    </a-form-item>
    
    <a-form-item field="phone" label="手机号">
      <a-input v-model="form.phone" placeholder="请输入手机号" />
    </a-form-item>
    
    <a-divider>密码设置</a-divider>
    
    <a-form-item field="password" label="密码">
      <a-input-password 
        v-model="form.password" 
        placeholder="请输入密码" 
      />
    </a-form-item>
    
    <a-form-item field="confirmPassword" label="确认密码">
      <a-input-password 
        v-model="form.confirmPassword" 
        placeholder="请再次输入密码" 
      />
    </a-form-item>
    
    <a-divider>其他信息</a-divider>
    
    <a-form-item field="gender" label="性别">
      <a-radio-group v-model="form.gender">
        <a-radio value="male">男</a-radio>
        <a-radio value="female">女</a-radio>
      </a-radio-group>
    </a-form-item>
    
    <a-form-item field="age" label="年龄">
      <a-input-number 
        v-model="form.age" 
        :min="1" 
        :max="120" 
        placeholder="请输入年龄" 
      />
    </a-form-item>
    
    <a-form-item field="remark" label="备注">
      <a-textarea 
        v-model="form.remark" 
        placeholder="请输入备注" 
        :max-length="200" 
        show-word-limit 
      />
    </a-form-item>
    
    <a-form-item :wrapper-col-props="{ offset: 6 }">
      <a-space>
        <a-button type="primary" html-type="submit">提交</a-button>
        <a-button @click="handleReset">重置</a-button>
      </a-space>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'
import { Message } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()

const form = reactive({
  username: '',
  email: '',
  phone: '',
  password: '',
  confirmPassword: '',
  gender: 'male',
  age: undefined as number | undefined,
  remark: ''
})

const rules = {
  username: [
    { required: true, message: '请输入用户名' },
    { minLength: 3, message: '用户名至少 3 个字符' }
  ],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ],
  phone: [
    { required: true, message: '请输入手机号' },
    { pattern: /^1[3-9]\d{9}$/, message: '手机号格式不正确' }
  ],
  password: [
    { required: true, message: '请输入密码' },
    { minLength: 6, message: '密码至少 6 位' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码' },
    {
      validator: (value, callback) => {
        if (value !== form.password) {
          callback('两次密码输入不一致')
        } else {
          callback()
        }
      }
    }
  ],
  age: [
    { type: 'number', min: 1, max: 120, message: '年龄必须在 1-120 之间' }
  ]
}

const handleSubmit = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      console.log('提交数据', form)
      Message.success('提交成功')
    }
  } catch (error) {
    Message.error('表单验证失败')
  }
}

const handleReset = () => {
  formRef.value?.resetFields()
}
</script>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/form)
- [Form API](https://arco.design/vue/component/form#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/form/interface.d.ts)
