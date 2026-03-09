# Icon 图标组件

Icon 组件用于显示图标，Arco Design Vue 支持多种图标使用方式。

## 目录

- [基础用法](#基础用法)
- [图标类型](#图标类型)
- [自定义图标](#自定义图标)
- [图标属性](#图标属性)
- [最佳实践](#最佳实践)

## 基础用法

### 项目图标使用方式

```vue
<template>
  <!-- 1. icon-park 图标（推荐） -->
  <i class="icon-park-outline:home" />
  <i class="icon-park-outline:setting" />
  <i class="icon-park-outline:user" />
  
  <!-- 2. tuboshi 图标 -->
  <i class="icon-tuboshi:home" />
  
  <!-- 3. 本地 SVG 图标 -->
  <i class="icon-svg:icon-1" />
</template>
```

### Arco 内置图标

```vue
<template>
  <!-- 使用 Arco 内置图标组件 -->
  <icon-home />
  <icon-setting />
  <icon-user />
</template>
```

## 图标类型

### icon-park 图标

项目默认使用 icon-park 图标库，支持多种风格：

```vue
<template>
  <!-- Outline 风格 -->
  <i class="icon-park-outline:home" />
  <i class="icon-park-outline:setting" />
  <i class="icon-park-outline:user" />
  
  <!-- Solid 风格 -->
  <i class="icon-park-solid:home" />
  <i class="icon-park-solid:setting" />
</template>
```

### tuboshi 图标

```vue
<template>
  <!-- 使用 tuboshi 图标库 -->
  <i class="icon-tuboshi:home" />
  <i class="icon-tuboshi:setting" />
</template>
```

### 本地 SVG 图标

将 SVG 文件放到 `src/assets/svgs/` 目录：

```vue
<template>
  <!-- 假设文件路径为 src/assets/svgs/icon-1.svg -->
  <i class="icon-svg:icon-1" />
</template>
```

## 自定义图标

### 在按钮中使用

```vue
<template>
  <a-button type="primary">
    <template #icon>
      <icon-plus />
    </template>
    添加
  </a-button>
  
  <a-button type="primary">
    <template #icon>
      <i class="icon-park-outline:plus" />
    </template>
    添加
  </a-button>
</template>
```

### 在输入框中使用

```vue
<template>
  <a-input placeholder="搜索">
    <template #prefix>
      <i class="icon-park-outline:search" />
    </template>
  </a-input>
  
  <a-input placeholder="邮箱">
    <template #suffix>
      <i class="icon-park-outline:mail" />
    </template>
  </a-input>
</template>
```

### 图标大小和颜色

```vue
<template>
  <!-- 使用 class 控制大小 -->
  <i class="icon-park-outline:home text-16" />
  <i class="icon-park-outline:home text-24" />
  <i class="icon-park-outline:home text-32" />
  
  <!-- 使用 style 控制大小和颜色 -->
  <i class="icon-park-outline:home" style="font-size: 24px; color: red;" />
  
  <!-- 使用 class 控制颜色 -->
  <i class="icon-park-outline:home text-primary" />
  <i class="icon-park-outline:home text-red-500" />
</template>
```

## 图标属性

### 使用 UnoCSS 类

```vue
<template>
  <!-- 大小 -->
  <i class="icon-park-outline:home text-16" />  <!-- 16px -->
  <i class="icon-park-outline:home text-20" />  <!-- 20px -->
  <i class="icon-park-outline:home text-24" />  <!-- 24px -->
  
  <!-- 颜色 -->
  <i class="icon-park-outline:home text-blue-500" />
  <i class="icon-park-outline:home text-green-500" />
  <i class="icon-park-outline:home text-red-500" />
  
  <!-- 对齐方式 -->
  <i class="icon-park-outline:home align-middle" />
  <i class="icon-park-outline:home vertical-middle" />
</template>
```

## 最佳实践

### 1. 统一使用 icon-park

```vue
<template>
  <!-- ✅ 推荐：统一使用 icon-park -->
  <i class="icon-park-outline:home" />
  <i class="icon-park-outline:setting" />
  
  <!-- ❌ 避免：混用多种图标库 -->
  <i class="icon-park-outline:home" />
  <icon-setting />
</template>
```

### 2. 图标语义化

```vue
<template>
  <!-- ✅ 推荐：图标含义明确 -->
  <i class="icon-park-outline:edit" />  <!-- 编辑 -->
  <i class="icon-park-outline:delete" />  <!-- 删除 -->
  <i class="icon-park-outline:search" />  <!-- 搜索 -->
  
  <!-- ❌ 避免：图标含义不明确 -->
  <i class="icon-park-outline:circle" />  <!-- 不清楚用途 -->
</template>
```

### 3. 图标和文字配合

```vue
<template>
  <!-- ✅ 推荐：图标和文字间距合理 -->
  <a-button type="primary">
    <template #icon>
      <i class="icon-park-outline:plus" />
    </template>
    添加
  </a-button>
  
  <!-- ✅ 推荐：纯图标按钮使用 title 提示 -->
  <a-button type="primary" shape="circle">
    <i class="icon-park-outline:plus" />
  </a-button>
</template>
```

### 4. 常用图标示例

```vue
<template>
  <!-- 操作图标 -->
  <i class="icon-park-outline:plus" />      <!-- 添加 -->
  <i class="icon-park-outline:edit" />      <!-- 编辑 -->
  <i class="icon-park-outline:delete" />    <!-- 删除 -->
  <i class="icon-park-outline:search" />    <!-- 搜索 -->
  <i class="icon-park-outline:refresh" />   <!-- 刷新 -->
  
  <!-- 状态图标 -->
  <i class="icon-park-outline:check" />     <!-- 成功 -->
  <i class="icon-park-outline:close" />     <!-- 关闭 -->
  <i class="icon-park-outline:warning" />   <!-- 警告 -->
  <i class="icon-park-outline:info" />      <!-- 信息 -->
  
  <!-- 导航图标 -->
  <i class="icon-park-outline:home" />      <!-- 首页 -->
  <i class="icon-park-outline:user" />      <!-- 用户 -->
  <i class="icon-park-outline:setting" />   <!-- 设置 -->
</template>
```

## 常见问题

### 1. 图标不显示

**问题**: 图标无法显示

**解决**: 检查图标包是否安装

```bash
# 安装 icon-park 图标包
pnpm add -D @iconify-json/icon-park-outline
```

### 2. 图标大小不一致

**问题**: 不同图标大小不一致

**解决**: 统一设置图标大小

```vue
<template>
  <!-- ✅ 使用统一的 class -->
  <i class="icon-park-outline:home text-16" />
  <i class="icon-park-outline:setting text-16" />
  
  <!-- ❌ 大小不一致 -->
  <i class="icon-park-outline:home" />
  <i class="icon-park-outline:setting text-24" />
</template>
```

### 3. 图标颜色问题

**问题**: 图标颜色无法修改

**解决**: 使用 `currentColor` 或直接设置颜色

```vue
<template>
  <!-- ✅ 使用 color 设置颜色 -->
  <i class="icon-park-outline:home text-blue-500" />
  
  <!-- ✅ 使用 style 设置颜色 -->
  <i class="icon-park-outline:home" style="color: blue;" />
</template>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/icon)
- [Icon Park](https://iconpark.oceanengine.com/official)
- [UnoCSS Icons](https://unocss.dev/presets/icons)
