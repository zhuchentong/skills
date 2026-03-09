# ConfigProvider 全局配置组件

ConfigProvider 组件用于全局配置 Arco Design Vue 组件的默认行为。

## 目录

- [基础用法](#基础用法)
- [国际化](#国际化)
- [组件尺寸](#组件尺寸)
- [最佳实践](#最佳实践)

## 基础用法

### 全局配置

```vue
<template>
  <a-config-provider>
    <App />
  </a-config-provider>
</template>
```

### 配置前缀

```vue
<template>
  <a-config-provider prefix-cls="custom">
    <App />
  </a-config-provider>
</template>
```

## 国际化

### 设置语言

```vue
<template>
  <a-config-provider :locale="locale">
    <App />
  </a-config-provider>
</template>

<script setup lang="ts">
import zhCN from '@arco-design/web-vue/es/locale/lang/zh-cn'
import enUS from '@arco-design/web-vue/es/locale/lang/en-us'

const locale = ref(zhCN)

const switchLanguage = () => {
  locale.value = locale.value === zhCN ? enUS : zhCN
}
</script>
```

### 动态切换

```vue
<template>
  <a-config-provider :locale="currentLocale">
    <a-space direction="vertical">
      <a-select v-model="lang" @change="handleLangChange">
        <a-option value="zh-CN">中文</a-option>
        <a-option value="en-US">English</a-option>
      </a-select>
      
      <a-date-picker />
      <a-pagination :total="100" />
    </a-space>
  </a-config-provider>
</template>

<script setup lang="ts">
import zhCN from '@arco-design/web-vue/es/locale/lang/zh-cn'
import enUS from '@arco-design/web-vue/es/locale/lang/en-us'

const lang = ref('zh-CN')
const currentLocale = ref(zhCN)

const handleLangChange = (value: string) => {
  currentLocale.value = value === 'zh-CN' ? zhCN : enUS
}
</script>
```

## 组件尺寸

### 全局尺寸

```vue
<template>
  <a-config-provider size="large">
    <a-space direction="vertical">
      <a-button>按钮</a-button>
      <a-input placeholder="输入框" />
      <a-select placeholder="选择器" />
    </a-space>
  </a-config-provider>
</template>
```

### 动态切换尺寸

```vue
<template>
  <a-config-provider :size="size">
    <a-space direction="vertical">
      <a-radio-group v-model="size" type="button">
        <a-radio value="mini">Mini</a-radio>
        <a-radio value="small">Small</a-radio>
        <a-radio value="medium">Medium</a-radio>
        <a-radio value="large">Large</a-radio>
      </a-radio-group>
      
      <a-button>按钮</a-button>
      <a-input placeholder="输入框" />
    </a-space>
  </a-config-provider>
</template>

<script setup lang="ts">
const size = ref<'mini' | 'small' | 'medium' | 'large'>('medium')
</script>
```

## 最佳实践

### 1. 应用入口配置

```vue
<template>
  <a-config-provider
    :locale="locale"
    :size="size"
    :update-at-scroll="true"
  >
    <router-view />
  </a-config-provider>
</template>

<script setup lang="ts">
import zhCN from '@arco-design/web-vue/es/locale/lang/zh-cn'

const locale = ref(zhCN)
const size = ref<'medium'>('medium')
</script>
```

### 2. 多语言支持

```vue
<template>
  <a-config-provider :locale="currentLocale">
    <a-layout>
      <a-layout-header>
        <a-menu mode="horizontal">
          <a-menu-item>首页</a-menu-item>
          <a-menu-item>关于</a-menu-item>
        </a-menu>
        
        <a-select
          v-model="currentLang"
          style="width: 120px"
          @change="handleLangChange"
        >
          <a-option value="zh-CN">简体中文</a-option>
          <a-option value="en-US">English</a-option>
          <a-option value="ja-JP">日本語</a-option>
        </a-select>
      </a-layout-header>
      
      <a-layout-content>
        <router-view />
      </a-layout-content>
    </a-layout>
  </a-config-provider>
</template>

<script setup lang="ts">
import zhCN from '@arco-design/web-vue/es/locale/lang/zh-cn'
import enUS from '@arco-design/web-vue/es/locale/lang/en-us'
import jaJP from '@arco-design/web-vue/es/locale/lang/ja-jp'

const currentLang = ref('zh-CN')
const currentLocale = ref(zhCN)

const localeMap = {
  'zh-CN': zhCN,
  'en-US': enUS,
  'ja-JP': jaJP
}

const handleLangChange = (lang: string) => {
  currentLocale.value = localeMap[lang as keyof typeof localeMap]
}
</script>
```

### 3. 嵌套配置

```vue
<template>
  <a-config-provider :size="'medium'">
    <a-space direction="vertical">
      <span>全局中等尺寸</span>
      <a-button>按钮</a-button>
      
      <a-config-provider :size="'large'">
        <span>局部大尺寸</span>
        <a-button>按钮</a-button>
      </a-config-provider>
    </a-space>
  </a-config-provider>
</template>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| prefix-cls | 类名前缀 | `string` | `'arco'` |
| locale | 语言包 | `ArcoLang` | `-` |
| size | 组件尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `-` |
| global | 是否全局生效 | `boolean` | `false` |
| update-at-scroll | 滚动时更新弹出层位置 | `boolean` | `true` |
| scroll-to-close | 滚动时关闭弹出层 | `boolean` | `false` |
| exchange-time | 交换时间格式 | `boolean` | `true` |

## 相关资源

- [官方文档](https://arco.design/vue/component/config-provider)
