---
name: arco-design-vue
description: Comprehensive Arco Design Vue (@arco-design/web-vue) component library reference and usage guide. MUST USE THIS SKILL when: (1) Working with Arco Design components (Table/表格、Form/表单、Modal/弹窗/对话框、Button/按钮、Input/输入框、Select/选择器/下拉、Upload/上传、DatePicker/日期选择、Message/消息提示等), (2) Asking how to use any UI component in Vue 3 project, (3) Implementing features like pagination/分页、sorting/排序、validation/验证、file upload/文件上传、form submit/表单提交, (4) Debugging component issues, (5) Mentioning Arco Design, Arco Vue, or component-related questions. Provides complete component APIs, props, events, slots, TypeScript types, code examples, and best practices from the installed @arco-design/web-vue library.
---

# Arco Design Vue

## 概述

本 skill 提供 Arco Design Vue 组件库的完整参考指南，帮助你正确使用 `@arco-design/web-vue` 组件。包含组件 API、使用示例、最佳实践和类型信息。

## 如何使用本 Skill

### 1. 查询组件使用方法

当需要了解某个组件的使用方法时：

```
示例问题：
- "如何使用 Table 组件？"
- "Button 组件有哪些属性？"
- "Form 表单如何进行表单验证？"
- "Modal 对话框如何自定义底部按钮？"
```

### 2. 获取组件 API 文档

查看组件的详细 API：

- **属性（Props）**: 组件的可配置属性
- **事件（Events）**: 组件触发的事件
- **插槽（Slots）**: 可自定义的内容区域
- **方法（Methods）**: 组件实例方法

### 3. 从 node_modules 获取类型信息

直接从安装的组件库中提取 TypeScript 类型定义：

```bash
# 组件类型定义位置
node_modules/@arco-design/web-vue/es/<component-name>/index.d.ts
node_modules/@arco-design/web-vue/es/<component-name>/interface.d.ts

# 组件元数据（包含所有组件的 API 信息）
node_modules/@arco-design/web-vue/json/web-types.json
```

## 组件分类

### 通用组件
Button、Icon、Link、Typography

### 布局组件
Divider、Grid、Layout、Space

### 数据展示
Avatar、Badge、Calendar、Card、Carousel、Collapse、Comment、Descriptions、Empty、Image、List、Popover、Statistic、Table、Tabs、Tag、Timeline、Tooltip、Tree

### 数据输入
AutoComplete、Cascader、Checkbox、ColorPicker、DatePicker、Form、Input、InputNumber、VerificationCode、InputTag、Mention、Radio、Rate、Select、Slider、Switch、Textarea、TimePicker、Transfer、TreeSelect、Upload

### 反馈组件
Alert、Drawer、Message、Modal、Notification、Popconfirm、Progress、Result、Spin、Skeleton

### 导航组件
Breadcrumb、Dropdown、Menu、PageHeader、Pagination、Steps

### 其他组件
Affix、Anchor、BackTop、ConfigProvider、ResizeBox、Trigger、Split、OverflowList、Scrollbar、Watermark

## 快速参考

### 常用组件快速链接

- **Button**: 按钮组件，支持多种类型和状态
- **Table**: 表格组件，支持排序、筛选、分页
- **Form**: 表单组件，支持表单验证
- **Modal**: 对话框组件，支持自定义内容
- **Input**: 输入框组件，支持多种输入类型
- **Select**: 选择器组件，支持单选和多选
- **DatePicker**: 日期选择器，支持日期范围选择
- **Upload**: 上传组件，支持文件上传

### 组件命名规范

- **组件标签**: 使用 `a-` 前缀，如 `<a-button>`、`<a-table>`
- **组件导入**: 自动导入已配置，无需手动 import
- **TypeScript 类型**: 从 `@arco-design/web-vue` 导入

## 最佳实践

### 1. 使用自动导入

项目已配置组件自动导入，无需手动 import：

```vue
<!-- ✅ 推荐：直接使用 -->
<template>
  <a-button type="primary">按钮</a-button>
</template>

<!-- ❌ 避免：手动导入 -->
<script setup>
import { Button } from '@arco-design/web-vue'
</script>
```

### 2. 函数式组件需要显示导入

Message、Modal、Notification 等全局 API **必须显示导入**：

```vue
<script setup lang="ts">
// ✅ 必须：显示导入全局 API
import { Message } from '@arco-design/web-vue'
import { Modal } from '@arco-design/web-vue'
import { Notification } from '@arco-design/web-vue'

const handleSubmit = () => {
  Message.success('操作成功')
}

const handleDelete = () => {
  Modal.confirm({
    title: '确认删除',
    content: '此操作不可恢复',
    onOk: () => {
      // 执行删除
    }
  })
}
</script>
```

**需要显示导入的全局 API：**
- `Message` - 全局消息提示（`Message.success()`, `Message.error()` 等）
- `Modal` - 对话框函数式调用（`Modal.confirm()`, `Modal.info()` 等）
- `Notification` - 通知提醒框（`Notification.success()`, `Notification.error()` 等）

### 3. 组件前缀

使用 `A` 前缀的 PascalCase 命名：

```vue
<!-- ✅ 推荐 -->
<AButton type="primary">按钮</AButton>
<ATable :data="tableData" />

<!-- ✅ 也可以 -->
<a-button type="primary">按钮</a-button>
<a-table :data="tableData" />
```

### 4. 主题定制

项目使用 `@arco-themes/vue-tuboshi` 主题，可通过 CSS 变量定制：

```css
:root {
  --primary-color: #1890ff;
}
```

### 5. 图标使用

```vue
<!-- icon-park 图标（默认） -->
<i class="icon-park-outline:home" />

<!-- tuboshi 图标 -->
<i class="icon-tuboshi:home" />

<!-- Arco 内置图标 -->
<template>
  <a-button>
    <template #icon>
      <icon-home />
    </template>
    首页
  </a-button>
</template>
```

## 获取帮助

### 在线文档

- **官方文档**: https://arco.design/vue/docs/start
- **组件列表**: https://arco.design/vue/component/button

### 本地资源

- **类型定义**: `node_modules/@arco-design/web-vue/es/*/index.d.ts`
- **组件元数据**: `node_modules/@arco-design/web-vue/json/web-types.json`
- **示例代码**: 查看项目中 `src/pages/` 目录下的现有用法

## 参考文档

详细的组件文档和使用示例，请查看 `references/` 目录：

### 📚 快速参考
- **[quick-start.md](references/quick-start.md)** - 快速上手指南，包含常用组件的基础用法
- **[component-index.md](references/component-index.md)** - 完整的组件索引（75 个组件）

### 🎯 组件详细文档（按需加载）
所有 75 个组件的详细文档位于 `references/components/` 目录：

#### ⭐⭐⭐ 高频组件
- **[Table](references/components/table.md)** - 表格组件，数据展示的核心
- **[Form](references/components/form.md)** - 表单组件，数据收集和验证
- **[Modal](references/components/modal.md)** - 对话框组件，用户确认和输入
- **[Message](references/components/message.md)** - 全局提示组件，操作反馈
- **[Upload](references/components/upload.md)** - 上传组件，文件处理
- **[Input](references/components/input.md)** - 输入框组件，文本输入
- **[Select](references/components/select.md)** - 选择器组件，下拉选择
- **[DatePicker](references/components/date-picker.md)** - 日期选择器
- **[Button](references/components/button.md)** - 按钮组件
- **[Pagination](references/components/pagination.md)** - 分页组件

其他组件可查看：
1. **组件索引**: `references/component-index.md` 中的组件概述
2. **官方文档**: https://arco.design/vue/component/[组件名]
3. **类型定义**: `node_modules/@arco-design/web-vue/es/[组件名]/interface.d.ts`

### 🔧 进阶指南
- **[best-practices.md](references/best-practices.md)** - 最佳实践、性能优化、类型安全
- **[troubleshooting.md](references/troubleshooting.md)** - 常见问题解决和故障排除

## 工作流程

当用户询问组件使用问题时，按以下步骤处理：

1. **识别组件**: 确定用户询问的是哪个组件
2. **查看索引**: 在上方"组件分类"中找到组件所属分类
3. **加载文档**: 
   - 如果是简单问题，直接从 `web-types.json` 或类型定义中提取信息
   - 如果是复杂问题，加载对应的 `references/components/*.md` 文件
4. **提供示例**: 给出实际的使用示例代码
5. **最佳实践**: 提供相关的最佳实践建议

## 示例场景

### 场景 1: 查询组件属性

**用户**: "Table 组件如何配置分页？"

**处理步骤**:
1. 识别组件：Table
2. 查看类型定义：`node_modules/@arco-design/web-vue/es/table/interface.d.ts`
3. 提供分页相关属性：`pagination` prop
4. 给出示例代码

### 场景 2: 调试组件问题

**用户**: "Form 表单验证不生效"

**处理步骤**:
1. 识别组件：Form
2. 加载 `references/components/data-entry.md` 中的 Form 部分
3. 检查常见问题：
   - 是否正确设置 `rules`
   - 是否使用 `a-form-item` 包裹
   - 是否调用 `validate` 方法
4. 提供调试建议和示例

### 场景 3: 查找组件用法

**用户**: "如何使用 Modal 对话框？"

**处理步骤**:
1. 识别组件：Modal
2. 从 `web-types.json` 提取 Modal 的属性和事件
3. 加载 `references/components/feedback.md` 中的 Modal 部分
4. 提供基础用法、高级用法和最佳实践

## 常见问题 (FAQ)

### 1. 组件导入问题

**问题**: 是否需要手动导入 Arco Design 组件？

**答案**: 分两种情况：

**普通组件（Button、Table、Form 等）**：❌ 不需要手动导入

```vue
<!-- ✅ 推荐：直接使用，自动导入 -->
<template>
  <AButton type="primary">按钮</AButton>
  <ATable :data="tableData" />
</template>
```

**函数式组件/全局 API（Message、Modal、Notification）**：✅ 必须显示导入

```vue
<script setup lang="ts">
// ✅ 必须：显示导入全局 API
import { Message } from '@arco-design/web-vue'
import { Modal } from '@arco-design/web-vue'
import { Notification } from '@arco-design/web-vue'

const handleSubmit = () => {
  Message.success('操作成功')
}

const handleDelete = () => {
  Modal.confirm({
    title: '确认删除',
    content: '此操作不可恢复',
    onOk: () => {
      // 执行删除
    }
  })
}
</script>
```

### 2. 组件前缀使用

**问题**: 应该使用 `AButton` 还是 `a-button`？

**答案**: ✅ 两种都可以，推荐使用 PascalCase (`AButton`)。

```vue
<!-- ✅ 推荐：PascalCase -->
<AButton type="primary">按钮</AButton>

<!-- ✅ 也可以：kebab-case -->
<a-button type="primary">按钮</a-button>
```

### 3. 图标使用问题

**问题**: 如何在项目中使用图标？

**答案**: 项目支持三种图标方式：

```vue
<!-- 1. icon-park 图标（默认推荐） -->
<i class="icon-park-outline:home" />

<!-- 2. tuboshi 图标 -->
<i class="icon-tuboshi:home" />

<!-- 3. 本地 SVG 图标（src/assets/svgs/） -->
<i class="icon-svg:icon-1" />

<!-- 4. Arco 内置图标 -->
<template>
  <AButton>
    <template #icon>
      <icon-home />
    </template>
    首页
  </AButton>
</template>
```

### 4. 表单验证不生效

**问题**: Form 表单验证规则配置了但不生效？

**答案**: 检查以下几点：

```vue
<script setup lang="ts">
// 1. 确保绑定 :rules
// 2. 确保使用 a-form-item 包裹
// 3. 确保设置 field 属性
// 4. 手动触发验证：formRef.value?.validate()

const rules = {
  username: [
    { required: true, message: '请输入用户名' },
    { minLength: 3, maxLength: 20, message: '用户名长度 3-20 个字符' }
  ]
}

const handleSubmit = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 验证通过，提交表单
    }
  } catch (error) {
    // 验证失败
    console.error('验证失败', error)
  }
}
</script>

<template>
  <AForm ref="formRef" :model="form" :rules="rules">
    <AFormItem field="username" label="用户名">
      <AInput v-model="form.username" />
    </AFormItem>
  </AForm>
</template>
```

### 5. Table 分页和排序

**问题**: Table 如何实现分页和排序？

**答案**: 使用 `pagination` 属性和 `sortable` 配置：

```vue
<script setup lang="ts">
const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0,
  showTotal: true,
  showJumper: true,
  showPageSize: true,
  pageSizeOptions: [10, 20, 50, 100]
})

const columns = [
  {
    title: '用户名',
    dataIndex: 'username',
    sortable: {
      sortDirections: ['ascend', 'descend']
    }
  }
]

const handleSorterChange = (dataIndex: string, direction: string) => {
  // 处理排序逻辑
  loadData()
}
</script>

<template>
  <ATable
    :data="tableData"
    :columns="columns"
    :pagination="pagination"
    @sorter-change="handleSorterChange"
  />
</template>
```

### 6. 文件上传限制

**问题**: Upload 组件如何限制文件类型和大小？

**答案**: 使用 `accept` 和自定义验证：

```vue
<script setup lang="ts">
const beforeUpload = (file: File) => {
  // 限制文件类型
  const isImage = ['image/jpeg', 'image/png', 'image/gif'].includes(file.type)
  if (!isImage) {
    Message.error('只能上传 JPG/PNG/GIF 格式的图片！')
    return false
  }
  
  // 限制文件大小（5MB）
  const isLt5M = file.size / 1024 / 1024 < 5
  if (!isLt5M) {
    Message.error('图片大小不能超过 5MB！')
    return false
  }
  
  return true
}
</script>

<template>
  <AUpload
    accept="image/jpeg,image/png,image/gif"
    :before-upload="beforeUpload"
  />
</template>
```

### 7. Select 远程搜索

**问题**: Select 如何实现远程搜索？

**答案**: 使用 `allow-search` 和 `@search` 事件：

```vue
<script setup lang="ts">
const options = ref([])
const loading = ref(false)

const handleSearch = debounce(async (value: string) => {
  if (!value) {
    options.value = []
    return
  }
  
  loading.value = true
  try {
    // 调用 API 搜索
    const result = await searchUsers(value)
    options.value = result.map(user => ({
      label: user.name,
      value: user.id
    }))
  } finally {
    loading.value = false
  }
}, 300)
</script>

<template>
  <ASelect
    v-model="selectedValue"
    :options="options"
    :loading="loading"
    allow-search
    @search="handleSearch"
  />
</template>
```

### 8. Modal 自定义底部

**问题**: Modal 如何自定义底部按钮？

**答案**: 使用 `#footer` 插槽：

```vue
<script setup lang="ts">
const visible = ref(false)
const loading = ref(false)

const handleConfirm = async () => {
  loading.value = true
  try {
    await deleteRecord()
    visible.value = false
    Message.success('删除成功')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <AModal v-model:visible="visible" title="确认删除">
    <div>确定要删除这条记录吗？</div>
    
    <template #footer>
      <AButton @click="visible = false">取消</AButton>
      <AButton
        type="primary"
        status="danger"
        :loading="loading"
        @click="handleConfirm"
      >
        确认删除
      </AButton>
    </template>
  </AModal>
</template>
```

### 9. Message 全局提示

**问题**: 如何使用全局提示组件？

**答案**: 直接导入使用，无需在模板中声明：

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleSubmit = async () => {
  try {
    await submitForm()
    Message.success('提交成功！')
  } catch (error) {
    Message.error('提交失败：' + error.message)
  }
}

// 其他方法
Message.info('这是一条提示')
Message.warning('这是一条警告')
Message.success('这是一条成功消息')
Message.error('这是一条错误消息')
</script>
```

### 10. 组件样式覆盖

**问题**: 如何覆盖组件的默认样式？

**答案**: 使用 `:deep()` 选择器或 CSS 变量：

```vue
<template>
  <ACard class="my-card">内容</ACard>
</template>

<style scoped>
/* 方式1: 使用 :deep() 深度选择器 */
.my-card :deep(.arco-card-header) {
  background-color: #f5f5f5;
  font-weight: bold;
}

/* 方式2: 使用 CSS 变量（推荐） */
:root {
  --primary-color: #1890ff;
}
</style>
```

## 更多帮助

如果遇到其他问题：

1. **查看组件文档**: `references/components/` 目录
2. **查看最佳实践**: `references/best-practices.md`
3. **查看故障排查**: `references/troubleshooting.md`
4. **查阅官方文档**: https://arco.design/vue/docs/start
