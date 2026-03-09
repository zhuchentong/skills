# 高级用法

本文档包含 modal-render 的高级用法和配置技巧。

## 目录

- [全屏模式](#全屏模式)
- [可拖拽对话框](#可拖拽对话框)
- [自定义背景色](#自定义背景色)
- [ESC 键关闭](#esc-键关闭)
- [点击遮罩关闭](#点击遮罩关闭)
- [隐藏头部](#隐藏头部)
- [自定义尺寸](#自定义尺寸)
- [挂载到 body](#挂载到-body)

---

## 全屏模式

适用于需要最大化内容展示空间的场景,如图片预览、数据表格等。

```ts
modal.open(
  MyComponent,
  {},
  {
    fullscreen: true,
    title: '全屏模态框',
  },
)
```

**典型用例:**
- 图片预览器
- 大型数据表格
- 复杂表单
- 文档编辑器

---

## 可拖拽对话框

允许用户通过拖拽标题栏来移动对话框位置。

```ts
modal.open(
  MyComponent,
  {},
  {
    draggable: true,
    title: '可拖拽',
  },
)
```

**注意事项:**
- 仅支持 `mode: 'dialog'` 模式
- 需要显示头部 (`header: true`) 才能拖拽
- 在移动端可能不太友好,建议仅桌面端使用

---

## 自定义背景色

通过 `backgroundColor` 和 `bodyStyle` 自定义模态框外观。

```ts
modal.open(
  MyComponent,
  {},
  {
    backgroundColor: '#f0f2f5',
    bodyStyle: { padding: '20px' },
  },
)
```

**常用配色方案:**

```ts
// 浅灰背景
{
  backgroundColor: '#f5f5f5',
  bodyStyle: { padding: '24px' }
}

// 白色背景 + 自定义内边距
{
  backgroundColor: '#ffffff',
  bodyStyle: { padding: '32px' }
}

// 深色主题
{
  backgroundColor: '#1f1f1f',
  bodyStyle: { color: '#ffffff', padding: '24px' }
}
```

---

## ESC 键关闭

允许用户按 ESC 键关闭模态框。

```ts
modal.open(
  MyComponent,
  {},
  {
    esc: true,
    closeable: true,
  },
)
```

**配置说明:**
- `esc: true` - 启用 ESC 键关闭
- `closeable: true` - 显示关闭按钮 (推荐同时启用)

---

## 点击遮罩关闭

允许用户点击遮罩层 (mask) 来关闭模态框。

```ts
modal.open(
  MyComponent,
  {},
  {
    maskClosable: true,
    title: '点击遮罩关闭',
  },
)
```

**适用场景:**
- 信息展示类弹窗
- 非关键操作
- 移动端友好

**不适用场景:**
- 表单填写 (可能误触导致数据丢失)
- 重要确认操作

---

## 隐藏头部

完全隐藏模态框头部,适合自定义布局。

```ts
modal.open(
  MyComponent,
  {},
  {
    header: false,
    footer: true,
  },
)
```

**注意事项:**
- 隐藏头部后,用户无法通过右上角关闭按钮关闭
- 需要提供其他关闭方式 (如自定义底部按钮)
- 适合完全自定义设计的场景

---

## 自定义尺寸

### 固定宽度

```ts
modal.open(
  MyComponent,
  {},
  {
    width: 800,
    title: '固定宽度',
  },
)
```

### 自定义高度 (抽屉模式)

```ts
modal.open(
  MyComponent,
  {},
  {
    mode: 'drawer',
    position: 'right',
    height: '80%',
    title: '自定义高度',
  },
)
```

### 使用预设尺寸

```ts
modal.open(
  MyComponent,
  {},
  {
    size: 'large',  // small | middle | large
    title: '大尺寸',
  },
)
```

**预设尺寸说明:**

| 尺寸 | 桌面端 | 移动端 |
|------|--------|--------|
| small | 520px | 50% |
| middle | 860px | 75% |
| large | 1190px | 90% |

### 响应式配置

在 ModalProvider 中配置预设尺寸:

```vue
<script setup lang="ts">
const store = useStore()

const modalSizes = store.app.envInfo.device.isMobile
  ? {
      small: '50%',
      middle: '75%',
      large: '90%',
    }
  : {
      small: 520,
      middle: 860,
      large: 1190,
    }
</script>

<template>
  <ModalProvider :sizes="modalSizes">
    <RouterView />
  </ModalProvider>
</template>
```

---

## 挂载到 body

适用于模态框内容需要脱离当前容器上下文的场景。

### 挂载到 body

```vue
<!-- App.vue -->
<ModalProvider :append-to-body="true">
  <RouterView />
</ModalProvider>
```

### 挂载到指定容器

```vue
<ModalProvider append-to-body="#modal-root">
  <App />
</ModalProvider>
```

**使用场景:**
- 避免 CSS 继承问题
- 避免 z-index 层级冲突
- 在 iframe 或特殊容器中使用

---

## 组合使用示例

### 全屏 + 可拖拽 + 自定义样式

```ts
modal.open(
  DataViewer,
  { data: largeDataset },
  {
    fullscreen: true,
    draggable: true,
    title: '数据查看器',
    bodyStyle: {
      padding: 0,
      backgroundColor: '#fafafa',
    },
    esc: true,
    closeable: true,
  },
)
```

### 底部抽屉 + 点击遮罩关闭

```ts
modal.open(
  ActionSheet,
  { actions: actionList },
  {
    mode: 'drawer',
    position: 'bottom',
    header: false,
    footer: false,
    maskClosable: true,
    bodyStyle: { padding: 0 },
  },
)
```

### 固定尺寸 + ESC 关闭 + 自定义背景

```ts
modal.open(
  FormComponent,
  {},
  {
    width: 600,
    height: 500,
    title: '编辑表单',
    esc: true,
    closeable: true,
    backgroundColor: '#f5f7fa',
    bodyStyle: { padding: '24px' },
  },
)
```
