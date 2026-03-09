# Switch 开关组件

Switch 是常用的开关切换组件，用于表示两种状态之间的切换。

## 目录

- [基础用法](#基础用法)
- [开关类型](#开关类型)
- [开关尺寸](#开关尺寸)
- [自定义值](#自定义值)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单开关

```vue
<template>
  <a-switch v-model="checked" />
</template>

<script setup lang="ts">
const checked = ref(false)
</script>
```

### 禁用状态

```vue
<template>
  <a-space>
    <a-switch v-model="checked1" disabled />
    <a-switch v-model="checked2" disabled />
  </a-space>
</template>

<script setup lang="ts">
const checked1 = ref(false)
const checked2 = ref(true)
</script>
```

### 加载状态

```vue
<template>
  <a-switch v-model="checked" loading />
</template>

<script setup lang="ts">
const checked = ref(true)
</script>
```

### 带文字

```vue
<template>
  <a-switch 
    v-model="checked" 
    checked-text="开"
    unchecked-text="关"
  />
</template>

<script setup lang="ts">
const checked = ref(true)
</script>
```

## 开关类型

### 圆形开关（默认）

```vue
<template>
  <a-switch v-model="checked" type="round" />
</template>
```

### 圆形按钮

```vue
<template>
  <a-switch v-model="checked" type="circle" />
</template>
```

### 线形开关

```vue
<template>
  <a-switch v-model="checked" type="line" />
</template>
```

## 开关尺寸

### 不同尺寸

```vue
<template>
  <a-space>
    <a-switch v-model="value1" size="small" />
    <a-switch v-model="value2" size="medium" />
  </a-space>
</template>
```

## 自定义值

### 自定义选中值

```vue
<template>
  <a-switch 
    v-model="value"
    :checked-value="1"
    :unchecked-value="0"
  />
  <p>当前值: {{ value }}</p>
</template>

<script setup lang="ts">
const value = ref(0)
</script>
```

### 自定义颜色

```vue
<template>
  <a-space>
    <a-switch 
      v-model="value1"
      checked-color="#00b42a"
      unchecked-color="#f53f3f"
    />
    <a-switch 
      v-model="value2"
      checked-color="#165dff"
      unchecked-color="#c9cdd4"
    />
  </a-space>
</template>
```

### 字符串值

```vue
<template>
  <a-switch 
    v-model="status"
    checked-value="active"
    unchecked-value="inactive"
  />
  <p>状态: {{ status }}</p>
</template>

<script setup lang="ts">
const status = ref('inactive')
</script>
```

## 最佳实践

### 1. 表单中的开关

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="emailNotification" label="邮件通知">
      <a-switch v-model="form.emailNotification" />
    </a-form-item>
    
    <a-form-item field="smsNotification" label="短信通知">
      <a-switch v-model="form.smsNotification" />
    </a-form-item>
    
    <a-form-item field="darkMode" label="深色模式">
      <a-switch v-model="form.darkMode" />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  emailNotification: true,
  smsNotification: false,
  darkMode: false
})
</script>
```

### 2. 确认操作

```vue
<template>
  <a-switch 
    v-model="enabled"
    :before-change="handleBeforeChange"
  />
</template>

<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

const enabled = ref(false)

const handleBeforeChange = async (value: boolean) => {
  return new Promise((resolve) => {
    Modal.confirm({
      title: '确认操作',
      content: `确定要${value ? '开启' : '关闭'}吗？`,
      onOk: () => resolve(true),
      onCancel: () => resolve(false)
    })
  })
}
</script>
```

### 3. 异步操作

```vue
<template>
  <a-switch 
    v-model="enabled"
    :loading="loading"
    @change="handleChange"
  />
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const enabled = ref(false)
const loading = ref(false)

const handleChange = async (value: boolean) => {
  loading.value = true
  try {
    await updateStatus(value)
    Message.success(`${value ? '开启' : '关闭'}成功`)
  } catch (error) {
    enabled.value = !value
    Message.error('操作失败')
  } finally {
    loading.value = false
  }
}
</script>
```

### 4. 权限控制

```vue
<template>
  <a-card title="权限设置">
    <a-space direction="vertical" fill>
      <div v-for="permission in permissions" :key="permission.key">
        <div style="display: flex; justify-content: space-between; align-items: center">
          <span>{{ permission.label }}</span>
          <a-switch 
            v-model="permission.enabled"
            @change="(value) => handlePermissionChange(permission.key, value)"
          />
        </div>
      </div>
    </a-space>
  </a-card>
</template>

<script setup lang="ts">
const permissions = ref([
  { key: 'read', label: '查看权限', enabled: true },
  { key: 'write', label: '编辑权限', enabled: false },
  { key: 'delete', label: '删除权限', enabled: false }
])

const handlePermissionChange = (key: string, value: boolean) => {
  console.log(`权限 ${key} ${value ? '开启' : '关闭'}`)
}
</script>
```

### 5. 系统设置

```vue
<template>
  <a-card title="系统设置">
    <a-descriptions :column="1" bordered>
      <a-descriptions-item label="自动保存">
        <a-switch v-model="settings.autoSave" />
      </a-descriptions-item>
      
      <a-descriptions-item label="实时预览">
        <a-switch v-model="settings.realTimePreview" />
      </a-descriptions-item>
      
      <a-descriptions-item label="声音提示">
        <a-switch v-model="settings.soundEnabled" />
      </a-descriptions-item>
      
      <a-descriptions-item label="桌面通知">
        <a-switch v-model="settings.desktopNotification" />
      </a-descriptions-item>
    </a-descriptions>
  </a-card>
</template>

<script setup lang="ts">
const settings = reactive({
  autoSave: true,
  realTimePreview: false,
  soundEnabled: true,
  desktopNotification: false
})
</script>
```

## 常见问题

### 1. 开关值类型错误

**问题**: 开关值类型不匹配

**解决**: 使用正确的类型

```vue
<script setup lang="ts">
// ❌ 错误：使用字符串
const value = ref('')

// ✅ 正确：使用布尔值
const value = ref(false)

// ✅ 正确：自定义值
const value = ref(0)
</script>

<template>
  <a-switch 
    v-model="value"
    :checked-value="1"
    :unchecked-value="0"
  />
</template>
```

### 2. 开关不响应

**问题**: 点击开关没有反应

**解决**: 检查是否禁用或加载中

```vue
<template>
  <!-- ❌ 错误：一直处于加载状态 -->
  <a-switch v-model="value" loading />
  
  <!-- ✅ 正确：动态控制加载状态 -->
  <a-switch v-model="value" :loading="loading" />
</template>

<script setup lang="ts">
const loading = ref(false)
</script>
```

### 3. 自定义值不生效

**问题**: 设置了 checked-value 但值不正确

**解决**: 检查初始值

```vue
<script setup lang="ts">
// ❌ 错误：初始值不是 checked-value 或 unchecked-value
const value = ref('yes')

// ✅ 正确：初始值是 unchecked-value
const value = ref(0)
</script>

<template>
  <a-switch 
    v-model="value"
    :checked-value="1"
    :unchecked-value="0"
  />
</template>
```

### 4. 开关样式问题

**问题**: 开关文字显示不全

**解决**: 使用合适的尺寸或缩短文字

```vue
<template>
  <!-- ❌ 错误：文字太长 -->
  <a-switch 
    v-model="value"
    checked-text="已开启"
    unchecked-text="已关闭"
    size="small"
  />
  
  <!-- ✅ 正确：缩短文字 -->
  <a-switch 
    v-model="value"
    checked-text="开"
    unchecked-text="关"
    size="small"
  />
</template>
```

## 完整示例

```vue
<template>
  <div class="switch-demo">
    <!-- 基础用法 -->
    <a-card title="基础用法" style="margin-bottom: 16px">
      <a-space direction="vertical">
        <div>
          <span style="margin-right: 8px">默认开关</span>
          <a-switch v-model="value1" />
        </div>
        
        <div>
          <span style="margin-right: 8px">带文字</span>
          <a-switch 
            v-model="value2"
            checked-text="开"
            unchecked-text="关"
          />
        </div>
        
        <div>
          <span style="margin-right: 8px">禁用状态</span>
          <a-switch v-model="value3" disabled />
        </div>
        
        <div>
          <span style="margin-right: 8px">加载状态</span>
          <a-switch v-model="value4" loading />
        </div>
      </a-space>
    </a-card>
    
    <!-- 开关类型 -->
    <a-card title="开关类型" style="margin-bottom: 16px">
      <a-space>
        <div>
          <span style="margin-right: 8px">圆形</span>
          <a-switch v-model="value5" type="round" />
        </div>
        
        <div>
          <span style="margin-right: 8px">圆线</span>
          <a-switch v-model="value6" type="circle" />
        </div>
        
        <div>
          <span style="margin-right: 8px">线形</span>
          <a-switch v-model="value7" type="line" />
        </div>
      </a-space>
    </a-card>
    
    <!-- 自定义颜色 -->
    <a-card title="自定义颜色" style="margin-bottom: 16px">
      <a-space>
        <a-switch 
          v-model="value8"
          checked-color="#00b42a"
          unchecked-color="#f53f3f"
        />
        <a-switch 
          v-model="value9"
          checked-color="#165dff"
          unchecked-color="#c9cdd4"
        />
        <a-switch 
          v-model="value10"
          checked-color="#722ed1"
          unchecked-color="#c9cdd4"
        />
      </a-space>
    </a-card>
    
    <!-- 权限设置 -->
    <a-card title="权限设置">
      <a-space direction="vertical" fill>
        <div 
          v-for="permission in permissions" 
          :key="permission.key"
          style="display: flex; justify-content: space-between; align-items: center"
        >
          <span>{{ permission.label }}</span>
          <a-switch 
            v-model="permission.enabled"
            @change="(value) => handlePermissionChange(permission.key, value)"
          />
        </div>
      </a-space>
      
      <a-divider />
      <a-button type="primary" @click="handleSave">保存设置</a-button>
    </a-card>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const value1 = ref(false)
const value2 = ref(true)
const value3 = ref(true)
const value4 = ref(true)
const value5 = ref(false)
const value6 = ref(false)
const value7 = ref(false)
const value8 = ref(true)
const value9 = ref(false)
const value10 = ref(true)

const permissions = ref([
  { key: 'read', label: '查看权限', enabled: true },
  { key: 'write', label: '编辑权限', enabled: false },
  { key: 'delete', label: '删除权限', enabled: false },
  { key: 'admin', label: '管理员权限', enabled: false }
])

const handlePermissionChange = (key: string, value: boolean) => {
  console.log(`权限 ${key} ${value ? '开启' : '关闭'}`)
}

const handleSave = () => {
  Message.success('权限设置保存成功')
  console.log('Permissions:', permissions.value)
}
</script>

<style scoped>
.switch-demo {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/switch)
- [Switch API](https://arco.design/vue/component/switch#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/switch/switch.d.ts)
