# VerificationCode 验证码输入框组件

VerificationCode 组件用于输入验证码，常用于短信验证、邮箱验证等场景。

## 目录

- [基础用法](#基础用法)
- [输入配置](#输入配置)
- [自定义样式](#自定义样式)
- [最佳实践](#最佳实践)

## 基础用法

### 简单验证码输入

```vue
<template>
  <a-verification-code v-model="code" />
</template>

<script setup lang="ts">
const code = ref('')
</script>
```

### 指定位数

```vue
<template>
  <a-verification-code v-model="code" :length="6" />
</template>

<script setup lang="ts">
const code = ref('')
</script>
```

### 带完成回调

```vue
<template>
  <a-verification-code
    v-model="code"
    :length="6"
    @finish="handleFinish"
  />
</template>

<script setup lang="ts">
const code = ref('')

const handleFinish = (value: string) => {
  console.log('验证码输入完成:', value)
  // 验证验证码
}
</script>
```

### 禁用状态

```vue
<template>
  <a-verification-code v-model="code" disabled />
</template>
```

### 只读状态

```vue
<template>
  <a-verification-code v-model="code" readonly />
</template>
```

## 输入配置

### 不同尺寸

```vue
<template>
  <a-space direction="vertical" :size="16">
    <a-verification-code v-model="code1" size="mini" />
    <a-verification-code v-model="code2" size="small" />
    <a-verification-code v-model="code3" size="medium" />
    <a-verification-code v-model="code4" size="large" />
  </a-space>
</template>

<script setup lang="ts">
const code1 = ref('')
const code2 = ref('')
const code3 = ref('')
const code4 = ref('')
</script>
```

### 密码模式

```vue
<template>
  <a-verification-code v-model="code" masked />
</template>

<script setup lang="ts">
const code = ref('')
</script>
```

### 错误状态

```vue
<template>
  <a-space direction="vertical">
    <a-verification-code v-model="code" :error="isError" />
    <a-button @click="isError = !isError">切换错误状态</a-button>
  </a-space>
</template>

<script setup lang="ts">
const code = ref('')
const isError = ref(false)
</script>
```

## 自定义样式

### 自定义分隔符

```vue
<template>
  <a-verification-code
    v-model="code"
    :length="6"
    :separator="renderSeparator"
  />
</template>

<script setup lang="ts">
import { h } from 'vue'

const code = ref('')

const renderSeparator = (index: number, character: string) => {
  if (index === 2) {
    return h('span', { class: 'separator' }, '-')
  }
  return null
}
</script>

<style scoped>
.separator {
  margin: 0 8px;
  color: var(--color-text-3);
}
</style>
```

### 自定义格式化

```vue
<template>
  <a-verification-code
    v-model="code"
    :formatter="formatCode"
  />
</template>

<script setup lang="ts">
const code = ref('')

const formatCode = (inputValue: string, index: number, value: string) => {
  // 只允许输入数字
  if (!/^\d*$/.test(inputValue)) {
    return false
  }
  return inputValue.toUpperCase()
}
</script>
```

## 最佳实践

### 1. 短信验证码

```vue
<template>
  <div class="sms-verification">
    <a-form :model="form" layout="vertical">
      <a-form-item label="验证码已发送至 138****8888">
        <a-verification-code
          v-model="form.code"
          :length="6"
          :disabled="loading"
          @finish="handleVerify"
        />
      </a-form-item>
      
      <a-form-item>
        <a-space>
          <a-button
            type="primary"
            :loading="loading"
            :disabled="countdown > 0 || !form.code"
            @click="handleVerify"
          >
            验证
          </a-button>
          
          <a-button
            :disabled="countdown > 0"
            @click="resendCode"
          >
            {{ countdown > 0 ? `${countdown}s 后重发` : '重新发送' }}
          </a-button>
        </a-space>
      </a-form-item>
    </a-form>
  </div>
</template>

<script setup lang="ts">
const form = reactive({
  code: ''
})
const loading = ref(false)
const countdown = ref(60)

let timer: number | null = null

const startCountdown = () => {
  countdown.value = 60
  timer = window.setInterval(() => {
    countdown.value--
    if (countdown.value <= 0) {
      clearInterval(timer!)
    }
  }, 1000)
}

const handleVerify = async () => {
  if (form.code.length !== 6) {
    Message.warning('请输入完整的验证码')
    return
  }
  
  loading.value = true
  try {
    // 验证验证码
    await verifyCode(form.code)
    Message.success('验证成功')
  } catch (error) {
    Message.error('验证码错误')
  } finally {
    loading.value = false
  }
}

const resendCode = async () => {
  try {
    await sendSMS()
    Message.success('验证码已发送')
    startCountdown()
  } catch (error) {
    Message.error('发送失败')
  }
}

const verifyCode = async (code: string) => {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (code === '123456') {
        resolve(true)
      } else {
        reject(new Error('验证码错误'))
      }
    }, 1000)
  })
}

const sendSMS = async () => {
  return new Promise(resolve => {
    setTimeout(resolve, 500)
  })
}

onMounted(() => {
  startCountdown()
})

onUnmounted(() => {
  if (timer) clearInterval(timer)
})
</script>
```

### 2. 邮箱验证码

```vue
<template>
  <div class="email-verification">
    <a-steps :current="currentStep">
      <a-step title="输入邮箱" />
      <a-step title="验证邮箱" />
      <a-step title="完成" />
    </a-steps>
    
    <div class="step-content">
      <template v-if="currentStep === 1">
        <a-form :model="form">
          <a-form-item field="email" label="邮箱地址">
            <a-input v-model="form.email" placeholder="请输入邮箱" />
          </a-form-item>
          <a-form-item>
            <a-button type="primary" @click="sendEmailCode">
              发送验证码
            </a-button>
          </a-form-item>
        </a-form>
      </template>
      
      <template v-else-if="currentStep === 2">
        <a-form :model="form">
          <a-form-item label="请输入邮箱中的验证码">
            <a-verification-code
              v-model="form.code"
              :length="6"
              @finish="handleVerify"
            />
          </a-form-item>
          <a-form-item>
            <a-space>
              <a-button type="primary" :loading="loading" @click="handleVerify">
                验证
              </a-button>
              <a-button @click="currentStep = 1">返回</a-button>
            </a-space>
          </a-form-item>
        </a-form>
      </template>
      
      <template v-else>
        <a-result status="success" title="验证成功">
          <template #extra>
            <a-button type="primary">继续</a-button>
          </template>
        </a-result>
      </template>
    </div>
  </div>
</template>

<script setup lang="ts">
const currentStep = ref(1)
const loading = ref(false)
const form = reactive({
  email: '',
  code: ''
})

const sendEmailCode = async () => {
  if (!form.email) {
    Message.warning('请输入邮箱')
    return
  }
  
  try {
    await sendEmail(form.email)
    Message.success('验证码已发送')
    currentStep.value = 2
  } catch (error) {
    Message.error('发送失败')
  }
}

const handleVerify = async () => {
  if (form.code.length !== 6) return
  
  loading.value = true
  try {
    await verifyEmailCode(form.code)
    currentStep.value = 3
  } catch (error) {
    Message.error('验证码错误')
  } finally {
    loading.value = false
  }
}

const sendEmail = (email: string) => Promise.resolve()
const verifyEmailCode = (code: string) => Promise.resolve()
</script>

<style scoped>
.step-content {
  margin-top: 24px;
}
</style>
```

### 3. 支付密码

```vue
<template>
  <div class="payment-password">
    <a-modal
      v-model:visible="visible"
      title="请输入支付密码"
      :footer="false"
    >
      <div class="password-input">
        <a-verification-code
          v-model="password"
          :length="6"
          masked
          @finish="handleConfirm"
        />
      </div>
      
      <div class="password-actions">
        <a-button type="primary" long :loading="loading" @click="handleConfirm">
          确认支付
        </a-button>
      </div>
    </a-modal>
  </div>
</template>

<script setup lang="ts">
const visible = ref(false)
const password = ref('')
const loading = ref(false)

const handleConfirm = async () => {
  if (password.value.length !== 6) return
  
  loading.value = true
  try {
    await verifyPaymentPassword(password.value)
    Message.success('支付成功')
    visible.value = false
  } catch (error) {
    Message.error('密码错误')
  } finally {
    loading.value = false
  }
}

const verifyPaymentPassword = (password: string) => Promise.resolve()

const show = () => {
  password.value = ''
  visible.value = true
}

defineExpose({ show })
</script>

<style scoped>
.password-input {
  margin: 20px 0;
}

.password-actions {
  margin-top: 20px;
}
</style>
```

### 4. 表单集成

```vue
<template>
  <a-form ref="formRef" :model="form" :rules="rules">
    <a-form-item field="code" label="验证码">
      <a-space>
        <a-verification-code
          v-model="form.code"
          :length="6"
          :error="!!errors.code"
        />
        <a-button :disabled="countdown > 0" @click="sendCode">
          {{ countdown > 0 ? `${countdown}s` : '获取验证码' }}
        </a-button>
      </a-space>
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const formRef = ref()
const form = reactive({ code: '' })
const errors = reactive({ code: '' })
const countdown = ref(0)

const rules = {
  code: [{ required: true, message: '请输入验证码' }]
}

const sendCode = async () => {
  countdown.value = 60
  const timer = setInterval(() => {
    countdown.value--
    if (countdown.value <= 0) clearInterval(timer)
  }, 1000)
  
  Message.success('验证码已发送')
}

const handleSubmit = async () => {
  try {
    await formRef.value?.validate()
    console.log('提交:', form)
  } catch (error) {
    console.error('验证失败')
  }
}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| v-model | 绑定值 | `string` | `-` |
| default-value | 默认值 | `string` | `''` |
| length | 验证码长度 | `number` | `6` |
| size | 尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |
| disabled | 是否禁用 | `boolean` | `false` |
| readonly | 是否只读 | `boolean` | `false` |
| masked | 密码模式 | `boolean` | `false` |
| error | 错误状态 | `boolean` | `false` |
| separator | 分隔符渲染函数 | `(index: number, character: string) => VNode` | `-` |
| formatter | 格式化函数 | `(inputValue: string, index: number, value: string) => string \| boolean` | `-` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 值变化时触发 | `value: string` |
| finish | 输入完成时触发 | `value: string` |
| input | 输入时触发 | `inputValue: string, index: number, ev: Event` |

## 相关资源

- [官方文档](https://arco.design/vue/component/verification-code)
