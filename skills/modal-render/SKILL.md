---
name: modal-render
description: |
  Vue 3 模态框/抽屉组件库 @gopowerteam/modal-render 使用指南。
  
  使用此 skill 当需要:
  - 打开对话框 (dialog) 或抽屉 (drawer)
  - 实现确认对话框 (confirm/info/warning/error/success)
  - 在弹窗中提交表单
  - 图片或视频预览
  - 底部操作面板 (action sheet)
  - 需要全屏、可拖拽、自定义尺寸的弹窗
  - 嵌套多层弹窗
  - 使用 loading 状态
  - 自定义弹窗头部或底部
  
  关键词: modal, dialog, drawer, 弹窗, 对话框, 抽屉, useModal, ModalProvider, ModalFooter, ModalHeader, confirm, action sheet
---

# modal-render

Vue 3 模态框/抽屉渲染组件库,基于 Promise 风格 API,提供灵活的对话框和抽屉功能。

## 快速开始

### 1. ModalProvider 配置

项目已在 `src/App.vue` 中配置 ModalProvider，支持响应式尺寸（移动端/桌面端自适应）和路由切换自动关闭。

**无需额外配置，可直接使用。**

<details>
<summary>查看完整配置（仅供参考）</summary>

```vue
<script setup lang="ts">
import { ModalProvider } from '@gopowerteam/modal-render'

const store = useStore()
const modalSizes = store.app.envInfo.device.isMobile
  ? { small: '50%', middle: '75%', large: '90%' }
  : { small: 520, middle: 860, large: 1190 }

const modal = ref<InstanceType<typeof ModalProvider>>()
const router = useRouter()

router.beforeEach(() => {
  if (modal.value) modal.value.closeAll()
})
</script>

<template>
  <ModalProvider ref="modal" :sizes="modalSizes">
    <RouterView />
  </ModalProvider>
</template>
```

</details>

### 2. 样式导入

在入口文件 `main.ts` 中导入样式:

```ts
import '@gopowerteam/modal-render/dist/style.css'
```

### 3. 基础使用

```vue
<script setup lang="ts">
const modal = useModal()

function openModal() {
  modal.open(
    MyComponent,
    { /* props */ },
    {
      title: '标题',
      footer: true,
      onOk({ close }) {
        close()
      },
    },
  )
}
</script>

<template>
  <AButton @click="openModal">打开弹窗</AButton>
</template>
```

### 4. TSX 调用方式

modal.open 支持 TSX 调用方式，适合简单场景：

#### 方式一：直接传入 JSX 元素（推荐用于简单内容）

```vue
<script setup lang="ts">
const modal = useModal()

function showInfo() {
  modal.open(
    <div class="p-4">
      <h3 class="text-lg font-bold mb-2">提示</h3>
      <p class="text-gray-600">这是一条提示信息</p>
    </div>,
    {},
    {
      title: '信息',
      footer: true
    }
  )
}
</script>
```

#### 方式二：使用独立组件文件（推荐用于复杂内容）

当内容复杂时，应该创建独立的组件文件：

**创建 .tsx 组件文件**：

```tsx
// src/components/UserDetail.tsx
import type { FunctionalComponent } from 'vue'
import type { User } from '@/types'

interface UserDetailProps {
  user: User
}

const UserDetail: FunctionalComponent<UserDetailProps> = (props) => {
  const modal = useModal()
  
  return (
    <div class="p-4 space-y-3">
      <div class="flex items-center space-x-3">
        <AAvatar>{props.user.name[0]}</AAvatar>
        <div>
          <div class="font-bold">{props.user.name}</div>
          <div class="text-gray-500 text-sm">{props.user.email}</div>
        </div>
      </div>
      <ADivider />
      <div class="space-y-2">
        <div><strong>部门：</strong>{props.user.department}</div>
        <div><strong>职位：</strong>{props.user.position}</div>
        <div><strong>入职日期：</strong>{props.user.joinDate}</div>
      </div>
      <div class="flex justify-end space-x-2 mt-4">
        <AButton onClick={() => modal.close()}>关闭</AButton>
        <AButton type="primary" onClick={() => modal.close({ action: 'edit' })}>
          编辑
        </AButton>
      </div>
    </div>
  )
}

export default UserDetail
```

**在 Vue 文件中使用**：

```vue
<script setup lang="ts">
import UserDetail from '@/components/UserDetail.tsx'

const modal = useModal()

function showUserDetail(user: User) {
  const instance = modal.open(
    UserDetail,
    { user },
    { title: '用户详情' }
  )
  
  instance.then((result) => {
    if (result?.action === 'edit') {
      // 处理编辑逻辑
    }
  })
}
</script>
```

**或者使用 .vue 组件文件**：

```vue
<!-- src/components/UserDetail.vue -->
<script setup lang="ts">
import type { User } from '@/types'

interface Props {
  user: User
}

const props = defineProps<Props>()
const modal = useModal()
</script>

<template>
  <div class="p-4 space-y-3">
    <div class="flex items-center space-x-3">
      <AAvatar>{{ user.name[0] }}</AAvatar>
      <div>
        <div class="font-bold">{{ user.name }}</div>
        <div class="text-gray-500 text-sm">{{ user.email }}</div>
      </div>
    </div>
    <ADivider />
    <div class="space-y-2">
      <div><strong>部门：</strong>{{ user.department }}</div>
      <div><strong>职位：</strong>{{ user.position }}</div>
      <div><strong>入职日期：</strong>{{ user.joinDate }}</div>
    </div>
    <div class="flex justify-end space-x-2 mt-4">
      <AButton @click="modal.close()">关闭</AButton>
      <AButton type="primary" @click="modal.close({ action: 'edit' })">
        编辑
      </AButton>
    </div>
  </div>
</template>
```

### 选择建议

| 场景 | 推荐方式 | 原因 |
|------|---------|------|
| 简单提示/确认框 | 直接 JSX | 代码简洁，无需创建文件 |
| 简单详情展示 | 直接 JSX | 快速实现，代码集中 |
| 需要响应式状态 | .vue 组件 | 支持 ref、computed，代码清晰 |
| 无状态复杂组件 | .tsx 组件 | 代码简洁，性能好 |
| 复杂业务逻辑 | .vue 组件 | 便于维护和复用 |
| 需要 CSS 作用域 | .vue 组件 | 支持 `<style scoped>` |
| 表单场景 | FormRender 组件 | 类型安全，内置验证 |

### TSX 注意事项

1. **样式使用 class**：TSX 中使用 `class` 而不是 `className`
2. **事件命名**：使用 `onClick` 而不是 `@click`
3. **插槽语法**：TSX 中没有 `<slot>`，需要通过 props 传递渲染函数
4. **v-model**：需要手动实现双向绑定
5. **指令**：大多数 Vue 指令在 TSX 中不可用，需要用其他方式实现

> **最佳实践**：
> - 简单内容（< 20 行）：直接在 modal.open 中使用 JSX
> - 复杂内容（> 20 行）：创建独立的 .vue 或 .tsx 组件文件
> - 可复用内容：始终创建独立组件

---

## 快速参考

### 导入

以下内容已自动导入，无需手动 import：
- **Hooks**: `useModal`, `onSubmit`
- **组件**: `ModalProvider`, `ModalHeader`, `ModalFooter`

仅在使用 TypeScript 类型时需要导入：

```ts
import type { OpenModalOptions, SizeOptions, ShowLoadingOptions } from '@gopowerteam/modal-render'
```

### useModal 方法速查

```ts
const modal = useModal()

// 打开组件
modal.open(Component, props?, options?) → Promise<any> & { close }

// 预设对话框
modal.confirm({ title, content, onOk?, onCancel? })
modal.info({ title, content })
modal.success({ title, content })
modal.warning({ title, content })
modal.error({ title, content })

// 关闭
modal.close(data?)      // 关闭当前模态框
modal.closeAll()        // 关闭所有模态框

// 加载状态
modal.showLoading(options?) → () => void
modal.hideLoading()
```

### 常用 options 配置

```ts
// 基础对话框
{
  title: '标题',
  footer: true,
  onOk({ close }) { close() },
  onCancel() {}
}

// 抽屉
{
  mode: 'drawer',
  position: 'right',
  title: '标题'
}

// 全屏
{
  fullscreen: true
}

// 可拖拽
{
  draggable: true
}

// 点击遮罩关闭
{
  maskClosable: true
}

// 表单提交
{
  footer: true,
  form: 'formName',
  onOk: ({ close }) => {}
}
```

### onSubmit 用法

```ts
// 在模态框内容组件中
onSubmit((actions) => {
  actions.showLoading()
  // 异步操作完成后
  actions.close(data)
})
```

---

## useModal Hook API

### open()

打开自定义组件或预设对话框。

```ts
modal.open(
  component: Component,
  props?: Record<string, any>,
  options?: OpenModalOptions
): Promise<any> & { close: () => void }
```

**返回值**: 返回 Promise 和 close 方法,Promise resolve 的值即为 `close(data)` 传入的数据。

```ts
// async/await 方式
async function openAndWait() {
  const result = await modal.open(
    MyComponent,
    { message: 'Hello' },
    { title: '标题' }
  )
  console.log('模态框返回:', result)
}

// Promise + close 方式
const instance = modal.open(MyComponent, {}, { title: '标题' })
instance.then(result => console.log(result))
instance.close() // 主动关闭
```

### close()

关闭当前所在模态框。

```ts
modal.close() // 不传值,相当于取消
modal.close(data) // 传递数据,Promise 会 resolve 此数据
```

### closeAll()

关闭所有打开的模态框。

```ts
modal.closeAll()
```

### 预设对话框

```ts
// 确认对话框
modal.confirm({
  title: '提示',
  content: '确定要执行此操作吗?',
  async onOk() {
    await doSomething()
  },
  onCancel() {
    console.log('取消了')
  },
})

// 信息对话框
modal.info({ title: '提示', content: '操作成功' })
modal.success({ title: '完成', content: '保存成功' })
modal.warning({ title: '警告', content: '请检查输入' })
modal.error({ title: '错误', content: '操作失败' })
```

### showLoading() / hideLoading()

```ts
// 在模态框内容组件内使用
function handleAsync() {
  const closeLoading = modal.showLoading({ text: '处理中...' })
  
  fetchData().then(() => {
    closeLoading()
  })
}

// 全局 Loading (无需打开模态框)
function showGlobalLoading() {
  const close = modal.showLoading({ text: '加载中...' })
  setTimeout(() => close(), 3000)
}
```

---

## OpenModalOptions 配置项

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| mode | `'dialog' \| 'drawer'` | `'dialog'` | 显示模式 |
| position | `'top' \| 'right' \| 'bottom' \| 'left'` | `'right'` | 抽屉方向 (drawer 模式) |
| size | `'small' \| 'middle' \| 'large'` | `'middle'` | 预设尺寸 |
| width | `string \| number` | - | 自定义宽度 |
| height | `string \| number` | - | 自定义高度 |
| fullscreen | `boolean` | `false` | 全屏显示 |
| draggable | `boolean` | `false` | 可拖拽移动 |
| title | `string` | - | 标题文字 |
| header | `boolean` | `true` | 是否显示头部 |
| footer | `boolean` | `false` | 是否显示底部按钮 |
| closeable | `boolean` | `true` | 是否显示关闭按钮 |
| esc | `boolean` | `false` | 按 ESC 键关闭 |
| mask | `boolean` | `true` | 是否显示遮罩 |
| maskClosable | `boolean` | `false` | 点击遮罩关闭 |
| bodyStyle | `CSSProperties` | - | 内容区样式 |
| backgroundColor | `string` | - | 背景色 |
| submitText | `string` | `'确定'` | 确认按钮文字 |
| cancelText | `string` | `'取消'` | 取消按钮文字 |
| form | `string` | - | 关联表单的 name,配合 `onSubmit` 使用 |
| onOk | `(options: { close: () => void }) => void` | - | 确认回调 |
| onCancel | `() => void` | - | 取消回调 |

---

## 核心示例

### 示例 1: 基础对话框

```vue
<script setup lang="ts">
const modal = useModal()

function openDialog() {
  modal.open(
    MyComponent,
    { content: 'Hello' },
    {
      title: '基础对话框',
      footer: true,
      onOk({ close }) {
        close()
      },
    },
  )
}
</script>

<template>
  <AButton @click="openDialog">打开对话框</AButton>
</template>
```

### 示例 2: 抽屉模式

```vue
<script setup lang="ts">
const modal = useModal()

function openDrawer() {
  modal.open(
    MyComponent,
    {},
    {
      mode: 'drawer',
      position: 'right',
      title: '右侧抽屉',
      width: 600,
    },
  )
}
</script>
```

### 示例 3: 表单提交

**调用方:**

```vue
<script setup lang="ts">
const modal = useModal()

function openForm() {
  modal.open(
    UserForm,
    {},
    {
      title: '编辑用户',
      footer: true,
      form: 'userForm',
      onOk({ close }) {
        // 触发 form 提交
      },
    },
  )
}
</script>
```

**表单组件:**

```vue
<script setup lang="ts">
import { onSubmit } from '@gopowerteam/modal-render'
import { reactive } from 'vue'

const formModel = reactive({ name: '', email: '' })

onSubmit((modal) => {
  modal.showLoading()
  setTimeout(() => {
    modal.close(formModel)
  }, 1000)
})
</script>

<template>
  <AForm :model="formModel" name="userForm">
    <AFormItem field="name" label="姓名">
      <AInput v-model="formModel.name" />
    </AFormItem>
  </AForm>
</template>
```

**更多示例请参阅:** [references/examples.md](references/examples.md)

---

## 组件 API

### ModalProvider

最外层容器组件,用于提供模态框上下文。

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| appendToBody | `boolean \| string` | `false` | 是否挂载到 body |
| sizes | `SizeOptions` | `{ small: '50%', middle: '70%', large: '90%' }` | 预设尺寸配置 |
| maxWidth | `string \| number` | `'90%'` | 最大宽度 |
| maxHeight | `string \| number` | `'90%'` | 最大高度 |
| offset | `{ x?: number, y?: number }` | `{ x: 0, y: 0 }` | 偏移量 |

### ModalHeader

自定义模态框头部。

```vue
<template>
  <ModalHeader>
    <span>自定义标题</span>
  </ModalHeader>
</template>
```

### ModalFooter

自定义模态框底部。

```vue
<script setup lang="ts">
const modal = useModal()
</script>

<template>
  <ModalFooter>
    <AButton @click="modal.close()">关闭</AButton>
    <AButton type="primary" @click="modal.close({ saved: true })">保存</AButton>
  </ModalFooter>
</template>
```

---

## 项目集成说明

### ModalProvider 配置

项目已在 `src/App.vue` 中配置 ModalProvider，支持响应式尺寸（移动端/桌面端自适应）。

### 路由切换自动关闭

路由切换时会自动关闭所有模态框:

```ts
router.beforeEach(() => {
  if (modal.value) {
    modal.value.closeAll()
  }
})
```

---

## 注意事项

1. **必须在 ModalProvider 内使用**: `useModal` 必须在 `ModalProvider` 组件树内调用
2. **样式文件导入**: 记得在入口文件中导入 `dist/style.css`
3. **表单提交**: 使用 `onSubmit` 时需要配合 `form` 属性指定表单 name
4. **Promise 行为**: 调用 `close()` 时传入的数据会作为 Promise 的 resolve 值
5. **嵌套层级**: 组件会自动处理多层嵌套,无需额外配置

---

## 扩展资源

- **完整示例**: [references/examples.md](references/examples.md) - 包含所有 9 个完整示例
- **高级用法**: [references/advanced.md](references/advanced.md) - 全屏、可拖拽、自定义样式等
- **类型定义**: [references/types.md](references/types.md) - 完整的 TypeScript 类型定义
