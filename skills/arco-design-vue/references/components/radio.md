# Radio 单选框组件

Radio 是常用的单选组件，用于在一组选项中选择一个值。

## 目录

- [基础用法](#基础用法)
- [单选框组](#单选框组)
- [单选框类型](#单选框类型)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单单选框

```vue
<template>
  <a-radio v-model="checked">单选框</a-radio>
</template>

<script setup lang="ts">
const checked = ref(false)
</script>
```

### 禁用状态

```vue
<template>
  <a-space>
    <a-radio v-model="checked1" disabled>禁用未选中</a-radio>
    <a-radio v-model="checked2" disabled>禁用已选中</a-radio>
  </a-space>
</template>

<script setup lang="ts">
const checked1 = ref(false)
const checked2 = ref(true)
</script>
```

## 单选框组

### 基础单选框组

```vue
<template>
  <a-radio-group v-model="value">
    <a-radio value="apple">苹果</a-radio>
    <a-radio value="orange">橙子</a-radio>
    <a-radio value="banana">香蕉</a-radio>
  </a-radio-group>
</template>

<script setup lang="ts">
const value = ref('apple')
</script>
```

### 使用 options 属性

```vue
<template>
  <a-radio-group v-model="value" :options="options" />
</template>

<script setup lang="ts">
const value = ref('apple')

const options = [
  { value: 'apple', label: '苹果' },
  { value: 'orange', label: '橙子' },
  { value: 'banana', label: '香蕉' }
]
</script>
```

### 单选框组方向

```vue
<template>
  <a-space direction="vertical">
    <!-- 水平方向 -->
    <a-radio-group v-model="value1" direction="horizontal">
      <a-radio value="1">选项1</a-radio>
      <a-radio value="2">选项2</a-radio>
      <a-radio value="3">选项3</a-radio>
    </a-radio-group>
    
    <!-- 垂直方向 -->
    <a-radio-group v-model="value2" direction="vertical">
      <a-radio value="1">选项1</a-radio>
      <a-radio value="2">选项2</a-radio>
      <a-radio value="3">选项3</a-radio>
    </a-radio-group>
  </a-space>
</template>
```

## 单选框类型

### 按钮样式

```vue
<template>
  <a-radio-group v-model="value" type="button">
    <a-radio value="apple">苹果</a-radio>
    <a-radio value="orange">橙子</a-radio>
    <a-radio value="banana">香蕉</a-radio>
  </a-radio-group>
</template>
```

### 不同尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-radio-group v-model="value1" type="button" size="large">
      <a-radio value="1">大号</a-radio>
      <a-radio value="2">大号</a-radio>
    </a-radio-group>
    
    <a-radio-group v-model="value2" type="button" size="medium">
      <a-radio value="1">中号</a-radio>
      <a-radio value="2">中号</a-radio>
    </a-radio-group>
    
    <a-radio-group v-model="value3" type="button" size="small">
      <a-radio value="1">小号</a-radio>
      <a-radio value="2">小号</a-radio>
    </a-radio-group>
  </a-space>
</template>
```

## 最佳实践

### 1. 表单中的单选框

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="gender" label="性别">
      <a-radio-group v-model="form.gender">
        <a-radio value="male">男</a-radio>
        <a-radio value="female">女</a-radio>
      </a-radio-group>
    </a-form-item>
    
    <a-form-item field="size" label="尺寸">
      <a-radio-group v-model="form.size" type="button">
        <a-radio value="small">小</a-radio>
        <a-radio value="medium">中</a-radio>
        <a-radio value="large">大</a-radio>
      </a-radio-group>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  gender: '',
  size: 'medium'
})
</script>
```

### 2. 支付方式选择

```vue
<template>
  <div>
    <h3>选择支付方式</h3>
    <a-radio-group v-model="paymentMethod" direction="vertical">
      <a-radio value="wechat">
        <icon-wechat /> 微信支付
      </a-radio>
      <a-radio value="alipay">
        <icon-alipay /> 支付宝
      </a-radio>
      <a-radio value="bank">
        <icon-bank /> 银行卡
      </a-radio>
    </a-radio-group>
  </div>
</template>

<script setup lang="ts">
const paymentMethod = ref('wechat')
</script>
```

### 3. 配置选项

```vue
<template>
  <a-card title="显示设置">
    <a-space direction="vertical" fill>
      <div>
        <div style="margin-bottom: 8px">主题</div>
        <a-radio-group v-model="settings.theme" type="button">
          <a-radio value="light">浅色</a-radio>
          <a-radio value="dark">深色</a-radio>
          <a-radio value="auto">自动</a-radio>
        </a-radio-group>
      </div>
      
      <div>
        <div style="margin-bottom: 8px">语言</div>
        <a-radio-group v-model="settings.language" type="button">
          <a-radio value="zh-CN">中文</a-radio>
          <a-radio value="en-US">English</a-radio>
        </a-radio-group>
      </div>
      
      <div>
        <div style="margin-bottom: 8px">列表显示</div>
        <a-radio-group v-model="settings.displayMode">
          <a-radio value="list">列表</a-radio>
          <a-radio value="grid">网格</a-radio>
          <a-radio value="card">卡片</a-radio>
        </a-radio-group>
      </div>
    </a-space>
  </a-card>
</template>

<script setup lang="ts">
const settings = reactive({
  theme: 'light',
  language: 'zh-CN',
  displayMode: 'list'
})
</script>
```

### 4. 评分选择

```vue
<template>
  <div>
    <div style="margin-bottom: 8px">评分</div>
    <a-radio-group v-model="rating" type="button">
      <a-radio v-for="i in 5" :key="i" :value="i">
        {{ i }} 星
      </a-radio>
    </a-radio-group>
  </div>
</template>

<script setup lang="ts">
const rating = ref(5)
</script>
```

### 5. 地址选择

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="配送地址">
      <a-radio-group v-model="form.addressId" direction="vertical">
        <a-radio 
          v-for="address in addresses" 
          :key="address.id"
          :value="address.id"
        >
          <div>
            <div style="font-weight: bold">{{ address.name }} {{ address.phone }}</div>
            <div style="color: #999">{{ address.detail }}</div>
          </div>
        </a-radio>
      </a-radio-group>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const addresses = [
  {
    id: 1,
    name: '张三',
    phone: '13800138000',
    detail: '北京市朝阳区某某街道某某小区1号楼1单元101室'
  },
  {
    id: 2,
    name: '李四',
    phone: '13900139000',
    detail: '上海市浦东新区某某路某某大厦1001室'
  }
]

const form = reactive({
  addressId: 1
})
</script>
```

## 常见问题

### 1. 单选框组值类型错误

**问题**: 单选框组 v-model 类型不匹配

**解决**: 使用字符串或数字类型

```vue
<script setup lang="ts">
// ❌ 错误：使用数组
const value = ref([])

// ✅ 正确：使用字符串
const value = ref('')
</script>

<template>
  <a-radio-group v-model="value" />
</template>
```

### 2. 单选框值绑定问题

**问题**: 单选框值不更新

**解决**: 检查 value 属性

```vue
<template>
  <!-- ❌ 错误：没有 value -->
  <a-radio v-model="checked">选项</a-radio>
  
  <!-- ✅ 正确：有 value -->
  <a-radio v-model="checked" value="option1">选项</a-radio>
</template>
```

### 3. 单选框组样式问题

**问题**: 单选框组样式不符合预期

**解决**: 使用 type="button"

```vue
<template>
  <!-- 普通样式 -->
  <a-radio-group v-model="value">
    <a-radio value="1">选项1</a-radio>
  </a-radio-group>
  
  <!-- 按钮样式 -->
  <a-radio-group v-model="value" type="button">
    <a-radio value="1">选项1</a-radio>
  </a-radio-group>
</template>
```

### 4. 禁用单个选项

**问题**: 单选框组中禁用单个选项

**解决**: 使用 disabled 属性

```vue
<template>
  <a-radio-group v-model="value">
    <a-radio value="1">选项1</a-radio>
    <a-radio value="2" disabled>选项2（禁用）</a-radio>
    <a-radio value="3">选项3</a-radio>
  </a-radio-group>
</template>
```

## 完整示例

```vue
<template>
  <div class="radio-demo">
    <!-- 简单单选框 -->
    <a-card title="简单单选框" style="margin-bottom: 16px">
      <a-radio-group v-model="fruit">
        <a-radio value="apple">苹果</a-radio>
        <a-radio value="orange">橙子</a-radio>
        <a-radio value="banana">香蕉</a-radio>
      </a-radio-group>
      <p>已选: {{ fruit }}</p>
    </a-card>
    
    <!-- 按钮样式 -->
    <a-card title="按钮样式" style="margin-bottom: 16px">
      <a-radio-group v-model="size" type="button">
        <a-radio value="small">小号</a-radio>
        <a-radio value="medium">中号</a-radio>
        <a-radio value="large">大号</a-radio>
      </a-radio-group>
      <p>已选尺寸: {{ size }}</p>
    </a-card>
    
    <!-- 支付方式 -->
    <a-card title="支付方式" style="margin-bottom: 16px">
      <a-radio-group v-model="paymentMethod" direction="vertical">
        <a-radio value="wechat">
          <icon-wechat /> 微信支付
        </a-radio>
        <a-radio value="alipay">
          <icon-alipay /> 支付宝
        </a-radio>
        <a-radio value="bank">
          <icon-bank /> 银行卡
        </a-radio>
      </a-radio-group>
    </a-card>
    
    <!-- 配置选项 -->
    <a-card title="显示设置">
      <a-space direction="vertical" fill>
        <div>
          <div style="margin-bottom: 8px">主题</div>
          <a-radio-group v-model="settings.theme" type="button">
            <a-radio value="light">浅色</a-radio>
            <a-radio value="dark">深色</a-radio>
            <a-radio value="auto">自动</a-radio>
          </a-radio-group>
        </div>
        
        <div>
          <div style="margin-bottom: 8px">语言</div>
          <a-radio-group v-model="settings.language" type="button">
            <a-radio value="zh-CN">中文</a-radio>
            <a-radio value="en-US">English</a-radio>
          </a-radio-group>
        </div>
        
        <div>
          <div style="margin-bottom: 8px">列表显示</div>
          <a-radio-group v-model="settings.displayMode">
            <a-radio value="list">列表</a-radio>
            <a-radio value="grid">网格</a-radio>
            <a-radio value="card">卡片</a-radio>
          </a-radio-group>
        </div>
      </a-space>
      
      <a-divider />
      <a-button type="primary" @click="handleSave">保存设置</a-button>
    </a-card>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const fruit = ref('apple')
const size = ref('medium')
const paymentMethod = ref('wechat')

const settings = reactive({
  theme: 'light',
  language: 'zh-CN',
  displayMode: 'list'
})

const handleSave = () => {
  Message.success('设置保存成功')
  console.log('Settings:', settings)
}
</script>

<style scoped>
.radio-demo {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/radio)
- [Radio API](https://arco.design/vue/component/radio#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/radio/interface.d.ts)
