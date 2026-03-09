# ColorPicker 颜色选择器组件

ColorPicker 组件用于选择颜色，支持多种颜色格式和预设颜色。

## 目录

- [基础用法](#基础用法)
- [颜色格式](#颜色格式)
- [预设颜色](#预设颜色)
- [最佳实践](#最佳实践)

## 基础用法

### 简单颜色选择

```vue
<template>
  <a-color-picker v-model="color" />
</template>

<script setup lang="ts">
const color = ref('#165DFF')
</script>
```

### 带输入框

```vue
<template>
  <a-color-picker v-model="color" show-text />
</template>

<script setup lang="ts">
const color = ref('#165DFF')
</script>
```

### 禁用状态

```vue
<template>
  <a-color-picker v-model="color" disabled />
</template>
```

### 隐藏触发器

```vue
<template>
  <a-color-picker v-model="color" hide-trigger />
</template>
```

## 颜色格式

### HEX 格式

```vue
<template>
  <a-color-picker v-model="color" format="hex" />
  <p>当前颜色: {{ color }}</p>
</template>

<script setup lang="ts">
const color = ref('#165DFF')
</script>
```

### RGB 格式

```vue
<template>
  <a-color-picker v-model="color" format="rgb" />
  <p>当前颜色: {{ color }}</p>
</template>

<script setup lang="ts">
const color = ref('rgb(22, 93, 255)')
</script>
```

### HSB 格式

```vue
<template>
  <a-color-picker v-model="color" format="hsb" />
  <p>当前颜色: {{ color }}</p>
</template>

<script setup lang="ts">
const color = ref('hsb(215, 91, 100)')
</script>
```

## 预设颜色

### 自定义预设颜色

```vue
<template>
  <a-color-picker v-model="color" :preset-colors="presetColors" />
</template>

<script setup lang="ts">
const color = ref('#165DFF')
const presetColors = ref([
  '#165DFF',
  '#00B42A',
  '#FF7D00',
  '#F53F3F',
  '#722ED1',
  '#EB0AA4'
])
</script>
```

### 显示色阶

```vue
<template>
  <a-color-picker v-model="color" show-preset-colors />
</template>
```

## 最佳实践

### 1. 主题颜色选择

```vue
<template>
  <div class="theme-picker">
    <a-form :model="theme" layout="vertical">
      <a-form-item label="主题色">
        <a-color-picker v-model="theme.primaryColor" show-text />
      </a-form-item>
      <a-form-item label="成功色">
        <a-color-picker v-model="theme.successColor" show-text />
      </a-form-item>
      <a-form-item label="警告色">
        <a-color-picker v-model="theme.warningColor" show-text />
      </a-form-item>
      <a-form-item label="错误色">
        <a-color-picker v-model="theme.dangerColor" show-text />
      </a-form-item>
    </a-form>
    
    <a-button type="primary" @click="applyTheme">
      应用主题
    </a-button>
  </div>
</template>

<script setup lang="ts">
const theme = reactive({
  primaryColor: '#165DFF',
  successColor: '#00B42A',
  warningColor: '#FF7D00',
  dangerColor: '#F53F3F'
})

const applyTheme = () => {
  document.documentElement.style.setProperty('--primary-color', theme.primaryColor)
  document.documentElement.style.setProperty('--success-color', theme.successColor)
  document.documentElement.style.setProperty('--warning-color', theme.warningColor)
  document.documentElement.style.setProperty('--danger-color', theme.dangerColor)
  Message.success('主题已应用')
}
</script>
```

### 2. 品牌颜色选择器

```vue
<template>
  <div class="brand-color-picker">
    <a-space>
      <a-color-picker
        v-model="brandColor"
        :preset-colors="brandColors"
        show-text
        @change="handleColorChange"
      />
      <a-input v-model="brandColor" style="width: 120px" />
    </a-space>
    
    <div class="color-preview" :style="{ backgroundColor: brandColor }">
      预览效果
    </div>
  </div>
</template>

<script setup lang="ts">
const brandColor = ref('#165DFF')
const brandColors = ref([
  '#165DFF', '#0FC6C2', '#00B42A', '#FF7D00',
  '#F53F3F', '#722ED1', '#EB0AA4', '#86909C'
])

const handleColorChange = (color: string) => {
  console.log('颜色变化:', color)
}
</script>

<style scoped>
.color-preview {
  margin-top: 16px;
  padding: 20px;
  color: white;
  text-align: center;
  border-radius: 4px;
}
</style>
```

### 3. 表单集成

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="backgroundColor" label="背景颜色">
      <a-color-picker v-model="form.backgroundColor" show-text />
    </a-form-item>
    
    <a-form-item field="textColor" label="文字颜色">
      <a-color-picker v-model="form.textColor" show-text />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">保存</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  backgroundColor: '#FFFFFF',
  textColor: '#1D2129'
})

const rules = {
  backgroundColor: [{ required: true, message: '请选择背景颜色' }],
  textColor: [{ required: true, message: '请选择文字颜色' }]
}

const handleSubmit = () => {
  console.log('提交:', form)
}
</script>
```

### 4. 颜色对比检查

```vue
<template>
  <div class="contrast-checker">
    <a-row :gutter="16">
      <a-col :span="12">
        <a-form-item label="背景色">
          <a-color-picker v-model="bgColor" show-text />
        </a-form-item>
      </a-col>
      <a-col :span="12">
        <a-form-item label="文字色">
          <a-color-picker v-model="textColor" show-text />
        </a-form-item>
      </a-col>
    </a-row>
    
    <div class="preview" :style="previewStyle">
      这是预览文字
    </div>
    
    <a-alert
      :type="contrastRatio >= 4.5 ? 'success' : 'warning'"
      :content="`对比度: ${contrastRatio.toFixed(2)}`"
    />
  </div>
</template>

<script setup lang="ts">
const bgColor = ref('#FFFFFF')
const textColor = ref('#1D2129')

const previewStyle = computed(() => ({
  backgroundColor: bgColor.value,
  color: textColor.value,
  padding: '20px',
  marginTop: '16px',
  borderRadius: '4px'
}))

const contrastRatio = computed(() => {
  // 简化的对比度计算
  return 10
})
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| v-model | 绑定值 | `string` | `-` |
| format | 颜色格式 | `'hex' \| 'rgb' \| 'hsb'` | `'hex'` |
| disabled | 是否禁用 | `boolean` | `false` |
| show-text | 显示颜色值 | `boolean` | `false` |
| hide-trigger | 隐藏触发器 | `boolean` | `false` |
| show-preset-colors | 显示预设颜色 | `boolean` | `true` |
| preset-colors | 预设颜色 | `string[]` | `-` |
| size | 尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 颜色变化时触发 | `color: string` |
| popup-visible-change | 弹窗显示状态变化 | `visible: boolean` |

## 相关资源

- [官方文档](https://arco.design/vue/component/color-picker)
