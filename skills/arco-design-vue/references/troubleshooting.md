# Arco Design Vue 故障排除

本文档帮助你解决使用 Arco Design Vue 组件库时遇到的常见问题。

## 目录

- [安装和配置问题](#安装和配置问题)
- [组件使用问题](#组件使用问题)
- [样式问题](#样式问题)
- [TypeScript 问题](#typescript-问题)
- [性能问题](#性能问题)
- [其他问题](#其他问题)

## 安装和配置问题

### 组件没有自动导入

**问题**: 使用组件时提示未找到组件

**原因**: 自动导入配置错误或未生效

**解决方案**:

1. 检查 `vite.config.ts`:

```typescript
import Components from 'unplugin-vue-components/vite'
import { ArcoResolver } from 'unplugin-vue-components/resolvers'

export default defineConfig({
  plugins: [
    Components({
      resolvers: [
        ArcoResolver({
          sideEffect: true // 确保开启
        })
      ]
    })
  ]
})
```

2. 重启开发服务器:

```bash
pnpm dev
```

3. 清除缓存:

```bash
rm -rf node_modules/.vite
pnpm dev
```

---

### 样式未加载

**问题**: 组件显示但没有样式

**原因**: 样式文件未正确导入

**解决方案**:

1. 检查 `main.ts`:

```typescript
// main.ts
import { createApp } from 'vue'
import App from './App.vue'

// 导入 Arco Design 样式
import '@arco-design/web-vue/dist/arco.css'

const app = createApp(App)
app.mount('#app')
```

2. 如果使用按需加载，确保配置正确:

```typescript
// vite.config.ts
Components({
  resolvers: [
    ArcoResolver({
      sideEffect: true // 关键：自动导入样式
    })
  ]
})
```

---

### 版本不兼容

**问题**: 安装后出现各种奇怪的错误

**原因**: 包版本不兼容

**解决方案**:

1. 检查 `package.json` 中的版本:

```json
{
  "dependencies": {
    "@arco-design/web-vue": "2.56.3",
    "vue": "^3.5.0"
  }
}
```

2. 清除并重新安装:

```bash
rm -rf node_modules
rm pnpm-lock.yaml
pnpm install
```

3. 确保 Node.js 版本符合要求:

```bash
node -v # 应该 >= 24.0.0
```

---

## 组件使用问题

### 表单验证不生效

**问题**: 设置了 `rules` 但表单验证不起作用

**原因**: 多种可能

**解决方案**:

1. **检查 field 属性**:

```vue
<!-- ❌ 错误：缺少 field -->
<a-form-item label="姓名">
  <a-input v-model="form.name" />
</a-form-item>

<!-- ✅ 正确：添加 field -->
<a-form-item field="name" label="姓名">
  <a-input v-model="form.name" />
</a-form-item>
```

2. **检查 rules 结构**:

```vue
<script setup lang="ts">
// ✅ 正确的 rules 结构
const rules = {
  name: [
    { required: true, message: '请输入姓名' }
  ],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ]
}
</script>

<template>
  <a-form :model="form" :rules="rules">
    <!-- ... -->
  </a-form>
</template>
```

3. **手动触发验证**:

```vue
<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()

const handleSubmit = async () => {
  try {
    // ✅ 使用 await 等待验证结果
    const valid = await formRef.value?.validate()
    if (valid) {
      // 验证通过
    }
  } catch (error) {
    // 验证失败
    console.error('验证失败', error)
  }
}
</script>
```

4. **检查 model 绑定**:

```vue
<!-- ❌ 错误：缺少 model -->
<a-form :rules="rules">

<!-- ✅ 正确：添加 model -->
<a-form :model="form" :rules="rules">
```

---

### Table 分页不工作

**问题**: 点击分页器但数据没有变化

**原因**: 未处理 `page-change` 事件

**解决方案**:

```vue
<template>
  <!-- ❌ 错误：只设置了 pagination -->
  <a-table 
    :data="tableData" 
    :pagination="pagination"
  />

  <!-- ✅ 正确：处理 page-change 事件 -->
  <a-table 
    :data="tableData" 
    :pagination="pagination"
    @page-change="handlePageChange"
  />
</template>

<script setup lang="ts">
const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const tableData = ref([])

const loadData = async () => {
  const res = await api.getData({
    page: pagination.current,
    pageSize: pagination.pageSize
  })
  tableData.value = res.data
  pagination.total = res.total
}

// ✅ 关键：处理分页改变
const handlePageChange = (page: number) => {
  pagination.current = page
  loadData()
}

onMounted(() => {
  loadData()
})
</script>
```

---

### Modal 关闭问题

**问题**: Modal 点击确定后立即关闭，但异步操作还在进行

**原因**: 未阻止 Modal 自动关闭

**解决方案**:

```vue
<script setup lang="ts">
const visible = ref(false)

const handleOk = async () => {
  try {
    await saveData()
    visible.value = false // 手动关闭
    Message.success('保存成功')
  } catch (error) {
    Message.error('保存失败')
    // ❌ 不要设置 visible.value = false
    // ✅ 让 Modal 保持打开状态
    return false // 或者返回 false 阻止关闭
  }
}
</script>

<template>
  <a-modal 
    v-model:visible="visible"
    @ok="handleOk"
  >
    <!-- 内容 -->
  </a-modal>
</template>
```

---

### Select 选项不显示

**问题**: Select 组件绑定了 options 但选项不显示

**原因**: options 格式错误

**解决方案**:

```vue
<script setup lang="ts">
// ❌ 错误：options 格式不对
const options = [
  { text: '选项1', value: '1' }, // 应该是 label 而不是 text
  { text: '选项2', value: '2' }
]

// ✅ 正确：使用 label 和 value
const options = [
  { label: '选项1', value: '1' },
  { label: '选项2', value: '2' }
]

// 或者使用 TypeScript 类型
import type { SelectOption } from '@arco-design/web-vue'

const options: SelectOption[] = [
  { label: '选项1', value: '1' },
  { label: '选项2', value: '2' }
]
</script>

<template>
  <a-select v-model="value" :options="options" />
</template>
```

---

### Upload 上传失败

**问题**: Upload 组件上传文件时失败

**原因**: 多种可能

**解决方案**:

1. **检查 action 地址**:

```vue
<template>
  <!-- ❌ 错误：缺少 action -->
  <a-upload :file-list="fileList" />

  <!-- ✅ 正确：添加 action -->
  <a-upload 
    :file-list="fileList"
    action="/api/upload"
  />
</template>
```

2. **自定义上传方法**:

```vue
<script setup lang="ts">
const customRequest = async (options) => {
  const { file, onSuccess, onError } = options
  
  try {
    const formData = new FormData()
    formData.append('file', file)
    
    const res = await fetch('/api/upload', {
      method: 'POST',
      body: formData
    })
    
    const data = await res.json()
    onSuccess(data)
  } catch (error) {
    onError(error)
  }
}
</script>

<template>
  <a-upload :custom-request="customRequest" />
</template>
```

3. **处理文件大小限制**:

```vue
<script setup lang="ts">
const beforeUpload = (file) => {
  const limitSize = 10 * 1024 * 1024 // 10MB
  
  if (file.size > limitSize) {
    Message.error('文件大小不能超过 10MB')
    return false
  }
  
  return true
}
</script>

<template>
  <a-upload :before-upload="beforeUpload" />
</template>
```

---

## 样式问题

### 样式覆盖不生效

**问题**: 想要自定义组件样式但覆盖不生效

**原因**: CSS 优先级或作用域问题

**解决方案**:

1. **使用 :deep() 穿透作用域**:

```vue
<template>
  <a-button class="custom-button">按钮</a-button>
</template>

<style scoped>
/* ❌ 错误：无法覆盖组件内部样式 */
.custom-button .arco-btn {
  background: red;
}

/* ✅ 正确：使用 :deep() */
.custom-button :deep(.arco-btn) {
  background: red;
}

/* 或者直接在组件上使用 */
:deep(.arco-btn-primary) {
  background-color: #1890ff;
}
</style>
```

2. **使用 CSS 变量**:

```css
/* 全局样式 */
:root {
  --primary-color: #1890ff;
  --border-radius-small: 4px;
}

/* 组件样式 */
.custom-button {
  background-color: var(--primary-color);
}
```

3. **提高优先级**:

```css
/* 使用更具体的选择器 */
.my-page .custom-button :deep(.arco-btn) {
  background: red;
}

/* 或者使用 !important（不推荐） */
.custom-button :deep(.arco-btn) {
  background: red !important;
}
```

---

### 主题色不生效

**问题**: 修改了主题配置但颜色没有变化

**原因**: 主题配置错误或被覆盖

**解决方案**:

1. **检查主题包导入**:

```typescript
// main.ts
import '@arco-themes/vue-tuboshi/index.less' // 或 index.css
```

2. **检查 CSS 变量优先级**:

```css
/* 确保在主题样式之后导入自定义样式 */
/* main.ts */
import '@arco-design/web-vue/dist/arco.css'
import '@arco-themes/vue-tuboshi/index.css'
import './styles/custom.css' // 自定义样式在最后

/* custom.css */
:root {
  --primary-color: #1890ff !important; /* 提高优先级 */
}
```

---

### 响应式布局问题

**问题**: 在移动端布局错乱

**原因**: 未设置响应式样式

**解决方案**:

```vue
<template>
  <!-- ✅ 使用响应式栅格 -->
  <a-row :gutter="{ xs: 8, sm: 16, md: 24 }">
    <a-col :xs="24" :sm="12" :md="8">
      <div class="card">内容1</div>
    </a-col>
    <a-col :xs="24" :sm="12" :md="8">
      <div class="card">内容2</div>
    </a-col>
    <a-col :xs="24" :sm="12" :md="8">
      <div class="card">内容3</div>
    </a-col>
  </a-row>
</template>

<style scoped>
/* 使用媒体查询 */
@media (max-width: 768px) {
  .card {
    margin-bottom: 16px;
  }
}
</style>
```

---

## TypeScript 问题

### 类型定义错误

**问题**: 使用组件时 TypeScript 报错

**原因**: 缺少类型定义或类型不匹配

**解决方案**:

1. **安装类型定义**:

```bash
pnpm add -D @types/node
```

2. **使用正确的类型导入**:

```vue
<script setup lang="ts">
// ✅ 使用 type 导入类型
import type { 
  TableColumnData,
  FormInstance,
  SelectOption 
} from '@arco-design/web-vue'

const columns: TableColumnData[] = [
  {
    title: '姓名',
    dataIndex: 'name'
  }
]

const formRef = ref<FormInstance>()

const options: SelectOption[] = [
  { label: '选项1', value: '1' }
]
</script>
```

3. **定义接口**:

```vue
<script setup lang="ts">
// ✅ 定义数据接口
interface UserData {
  id: number
  name: string
  email: string
  age: number
}

const tableData = ref<UserData[]>([])

const columns: TableColumnData[] = [
  {
    title: 'ID',
    dataIndex: 'id'
  },
  {
    title: '姓名',
    dataIndex: 'name'
  }
]
</script>
```

---

### 组件实例类型错误

**问题**: 获取组件实例时类型错误

**原因**: 未指定组件实例类型

**解决方案**:

```vue
<script setup lang="ts">
import type { FormInstance, TableInstance } from '@arco-design/web-vue'

// ✅ 正确：指定组件实例类型
const formRef = ref<FormInstance>()
const tableRef = ref<TableInstance>()

const handleValidate = async () => {
  // ✅ 类型安全
  const valid = await formRef.value?.validate()
  return valid
}

const handleReload = () => {
  // ✅ 类型安全
  tableRef.value?.reload()
}
</script>

<template>
  <a-form ref="formRef">
    <!-- ... -->
  </a-form>
  
  <a-table ref="tableRef">
    <!-- ... -->
  </a-table>
</template>
```

---

## 性能问题

### 表格数据量大时卡顿

**问题**: Table 显示大量数据时性能很差

**原因**: 渲染太多 DOM 节点

**解决方案**:

1. **使用虚拟滚动**:

```vue
<template>
  <a-table
    :data="largeData"
    :virtual-list-props="{ height: 400 }"
  />
</template>
```

2. **使用分页**:

```vue
<template>
  <a-table
    :data="tableData"
    :pagination="{
      current: 1,
      pageSize: 20,
      total: total
    }"
    @page-change="handlePageChange"
  />
</template>
```

3. **减少列数**:

```vue
<script setup lang="ts">
// ❌ 避免：一次性渲染太多列
const columns = [
  // ... 20+ 列
]

// ✅ 推荐：只显示必要的列，其他通过展开显示
const columns = [
  { title: 'ID', dataIndex: 'id' },
  { title: '姓名', dataIndex: 'name' },
  { title: '操作', slotName: 'action' }
]
</script>
```

---

### 表单渲染慢

**问题**: 表单字段很多时渲染很慢

**原因**: 过多的响应式依赖

**解决方案**:

1. **使用 shallowRef**:

```vue
<script setup lang="ts">
// ❌ 避免：使用 ref
const form = ref({
  field1: '',
  field2: '',
  // ... 很多字段
})

// ✅ 推荐：使用 shallowRef
const form = shallowRef({
  field1: '',
  field2: '',
  // ... 很多字段
})
</script>
```

2. **分步表单**:

```vue
<template>
  <a-steps :current="currentStep">
    <a-step>基本信息</a-step>
    <a-step>详细信息</a-step>
    <a-step>确认提交</a-step>
  </a-steps>
  
  <!-- 根据步骤显示不同字段 -->
  <div v-if="currentStep === 0">
    <!-- 基本信息字段 -->
  </div>
  <div v-else-if="currentStep === 1">
    <!-- 详细信息字段 -->
  </div>
  <div v-else>
    <!-- 确认信息 -->
  </div>
</template>
```

---

## 其他问题

### 图标不显示

**问题**: 图标无法显示

**原因**: 图标包未安装或配置错误

**解决方案**:

1. **安装图标包**:

```bash
pnpm add -D @iconify-json/icon-park-outline
```

2. **检查 UnoCSS 配置**:

```typescript
// uno.config.ts
import { defineConfig, presetIcons } from 'unocss'

export default defineConfig({
  presets: [
    presetIcons({
      extraProperties: {
        'display': 'inline-block',
        'vertical-align': 'middle'
      }
    })
  ]
})
```

3. **使用正确的图标类名**:

```vue
<template>
  <!-- ✅ 正确 -->
  <i class="icon-park-outline:home" />
  <i class="icon-park-outline:setting" />
  
  <!-- ❌ 错误 -->
  <i class="icon-home" />
</template>
```

---

### 国际化问题

**问题**: 组件显示的是英文

**原因**: 未配置中文语言包

**解决方案**:

```typescript
// main.ts
import { createApp } from 'vue'
import ArcoVue from '@arco-design/web-vue'
import zhCN from '@arco-design/web-vue/es/locale/lang/zh-cn'

const app = createApp(App)
app.use(ArcoVue, {
  locale: zhCN
})
```

或者使用 ConfigProvider:

```vue
<template>
  <a-config-provider :locale="zhCN">
    <App />
  </a-config-provider>
</template>

<script setup lang="ts">
import zhCN from '@arco-design/web-vue/es/locale/lang/zh-cn'
</script>
```

---

### 日期格式化问题

**问题**: DatePicker 显示的日期格式不对

**原因**: 未设置 format

**解决方案**:

```vue
<template>
  <!-- ❌ 错误：使用默认格式 -->
  <a-date-picker v-model="date" />

  <!-- ✅ 正确：设置 format -->
  <a-date-picker 
    v-model="date"
    format="YYYY-MM-DD"
    value-format="YYYY-MM-DD"
  />
</template>

<script setup lang="ts">
import dayjs from 'dayjs'

const date = ref('2024-01-01')

// 格式化日期
const formattedDate = computed(() => {
  return dayjs(date.value).format('YYYY年MM月DD日')
})
</script>
```

---

## 获取更多帮助

如果以上解决方案都无法解决你的问题：

1. **查看官方文档**: https://arco.design/vue/docs/start
2. **搜索 GitHub Issues**: https://github.com/arco-design/arco-design-vue/issues
3. **查看项目文档**: [AGENTS.md](../../../AGENTS.md)
4. **检查类型定义**: `node_modules/@arco-design/web-vue/es/*/interface.d.ts`
5. **查看组件元数据**: `node_modules/@arco-design/web-vue/json/web-types.json`

## 调试技巧

### 1. 使用 Vue DevTools

安装 Vue DevTools 浏览器扩展，查看组件树和状态。

### 2. 检查控制台错误

打开浏览器控制台，查看是否有错误信息。

### 3. 使用 TypeScript 类型检查

```bash
pnpm type-check
```

### 4. 检查网络请求

打开浏览器 Network 面板，查看 API 请求是否正常。

### 5. 简化问题

创建一个最小复现示例，隔离问题：
- 移除不必要的代码
- 使用硬编码数据
- 简化组件结构
