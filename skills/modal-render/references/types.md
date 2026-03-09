# TypeScript 类型定义

本文档包含 modal-render 的完整 TypeScript 类型定义。

## 目录

- [SizeOptions](#sizeoptions)
- [ShowLoadingOptions](#showloadingoptions)
- [OpenModalOptions](#openmodaloptions)
- [ModalActions](#modalactions)

---

## SizeOptions

模态框预设尺寸配置。

```ts
interface SizeOptions {
  small: string | number
  middle: string | number
  large: string | number
}
```

**示例:**

```ts
const sizes: SizeOptions = {
  small: 520,      // 小尺寸: 520px
  middle: 860,     // 中尺寸: 860px
  large: 1190,     // 大尺寸: 1190px
}

// 或使用百分比 (移动端推荐)
const mobileSizes: SizeOptions = {
  small: '50%',    // 小尺寸: 50% 屏幕宽度
  middle: '75%',   // 中尺寸: 75% 屏幕宽度
  large: '90%',    // 大尺寸: 90% 屏幕宽度
}
```

---

## ShowLoadingOptions

加载状态配置选项。

```ts
interface ShowLoadingOptions {
  duration?: number  // 自动关闭时间 (毫秒)
  text?: string      // 加载提示文字
}
```

**属性说明:**

| 属性 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| duration | `number` | 否 | - | 自动关闭时间,单位毫秒。不设置则需手动关闭 |
| text | `string` | 否 | `'加载中...'` | 加载提示文字 |

**示例:**

```ts
// 基础用法
const closeLoading = modal.showLoading()

// 自定义文字
const closeLoading = modal.showLoading({ text: '处理中...' })

// 自动关闭 (3秒后)
modal.showLoading({ 
  text: '请稍候...',
  duration: 3000 
})

// 手动关闭
closeLoading()
```

---

## OpenModalOptions

模态框打开配置选项。

```ts
interface OpenModalOptions {
  // 显示模式
  mode?: 'dialog' | 'drawer'
  
  // 抽屉方向 (仅 drawer 模式)
  position?: 'top' | 'right' | 'bottom' | 'left'
  
  // 尺寸配置
  size?: 'small' | 'middle' | 'large'
  width?: string | number
  height?: string | number
  fullscreen?: boolean
  
  // 交互行为
  draggable?: boolean
  closeable?: boolean
  esc?: boolean
  mask?: boolean
  maskClosable?: boolean
  
  // 内容配置
  title?: string
  header?: boolean
  footer?: boolean
  bodyStyle?: CSSProperties
  backgroundColor?: string
  
  // 按钮配置
  submitText?: string
  cancelText?: string
  
  // 表单配置
  form?: string
  
  // 回调函数
  onOk?: (options: { close: () => void }) => void
  onCancel?: () => void
}
```

**属性分类说明:**

### 显示模式

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| mode | `'dialog' \| 'drawer'` | `'dialog'` | 显示模式: dialog (对话框) 或 drawer (抽屉) |
| position | `'top' \| 'right' \| 'bottom' \| 'left'` | `'right'` | 抽屉方向,仅 drawer 模式有效 |
| fullscreen | `boolean` | `false` | 是否全屏显示 |

### 尺寸配置

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| size | `'small' \| 'middle' \| 'large'` | `'middle'` | 使用预设尺寸 |
| width | `string \| number` | - | 自定义宽度,优先级高于 size |
| height | `string \| number` | - | 自定义高度,优先级高于 size |

### 交互行为

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| draggable | `boolean` | `false` | 是否可拖拽 (仅 dialog 模式) |
| closeable | `boolean` | `true` | 是否显示关闭按钮 |
| esc | `boolean` | `false` | 是否支持 ESC 键关闭 |
| mask | `boolean` | `true` | 是否显示遮罩层 |
| maskClosable | `boolean` | `false` | 是否点击遮罩关闭 |

### 内容配置

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| title | `string` | - | 标题文字 |
| header | `boolean` | `true` | 是否显示头部 |
| footer | `boolean` | `false` | 是否显示底部按钮 |
| bodyStyle | `CSSProperties` | - | 内容区自定义样式 |
| backgroundColor | `string` | - | 模态框背景色 |

### 按钮配置

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| submitText | `string` | `'确定'` | 确认按钮文字 |
| cancelText | `string` | `'取消'` | 取消按钮文字 |

### 表单配置

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| form | `string` | - | 关联表单的 name 属性,配合 onSubmit 使用 |

### 回调函数

| 属性 | 类型 | 说明 |
|------|------|------|
| onOk | `(options: { close: () => void }) => void` | 确认按钮回调 |
| onCancel | `() => void` | 取消按钮回调 |

**完整示例:**

```ts
const options: OpenModalOptions = {
  // 显示模式
  mode: 'dialog',
  
  // 尺寸
  size: 'middle',
  
  // 交互
  draggable: true,
  closeable: true,
  esc: true,
  maskClosable: false,
  
  // 内容
  title: '编辑用户',
  header: true,
  footer: true,
  bodyStyle: {
    padding: '24px',
    maxHeight: '600px',
    overflow: 'auto',
  },
  backgroundColor: '#ffffff',
  
  // 按钮
  submitText: '保存',
  cancelText: '取消',
  
  // 表单
  form: 'userForm',
  
  // 回调
  onOk: ({ close }) => {
    console.log('确认')
    close()
  },
  onCancel: () => {
    console.log('取消')
  },
}

modal.open(UserForm, {}, options)
```

---

## ModalActions

模态框操作方法接口。

```ts
interface ModalActions {
  // 打开模态框
  open: (
    component: Component | 'confirm' | 'info' | 'warning' | 'error' | 'success',
    props?: Record<string, any>,
    options?: OpenModalOptions
  ) => Promise<any> & { close: () => void }
  
  // 关闭指定模态框
  close: (id: string, data?: any) => void
  
  // 关闭所有模态框
  closeAll: () => void
  
  // 添加事件监听
  addEventListener: (
    id: string,
    event: 'submit',
    callback: (modal: ReturnType<typeof useModal>) => void
  ) => void
  
  // 显示加载状态
  showLoading: (id?: string, options?: ShowLoadingOptions) => () => void
  
  // 隐藏加载状态
  hideLoading: (id?: string) => void
}
```

**方法说明:**

### open()

打开模态框,返回 Promise 和 close 方法。

```ts
// 打开自定义组件
const instance = modal.open(
  MyComponent,
  { prop1: 'value1' },
  { title: '标题' }
)

// Promise 方式
instance.then(data => {
  console.log('返回数据:', data)
})

// 主动关闭
instance.close()
```

### close()

关闭指定 ID 的模态框。

```ts
// 不传数据
modal.close('modal-id')

// 传递数据
modal.close('modal-id', { saved: true })
```

### closeAll()

关闭所有打开的模态框。

```ts
modal.closeAll()
```

### addEventListener()

添加事件监听器。

```ts
modal.addEventListener('modal-id', 'submit', (modal) => {
  modal.showLoading()
  // 处理提交
  modal.close({ success: true })
})
```

### showLoading()

显示加载状态,返回关闭函数。

```ts
// 显示 loading
const closeLoading = modal.showLoading('modal-id', { text: '处理中...' })

// 关闭 loading
closeLoading()
```

### hideLoading()

隐藏加载状态。

```ts
modal.hideLoading('modal-id')
```

---

## 类型导入

```ts
import type {
  SizeOptions,
  ShowLoadingOptions,
  OpenModalOptions,
  ModalActions
} from '@gopowerteam/modal-render'
```
