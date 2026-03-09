# FormRender API 参考

## 目录

- [导出列表](#导出列表)
- [FormRender 组件](#formrender-组件)
  - [Props](#props)
  - [Events](#events)
  - [Expose Methods](#expose-methods)
  - [Slots](#slots)
- [表单字段类型](#表单字段类型)
  - [Input 输入框](#input-输入框)
  - [Textarea 文本域](#textarea-文本域)
  - [Select 选择器](#select-选择器)
  - [TreeSelect 树选择](#treeselect-树选择)
  - [Cascader 级联选择](#cascader-级联选择)
  - [Radio 单选框](#radio-单选框)
  - [Switch 开关](#switch-开关)
  - [Date 日期选择](#date-日期选择)
  - [DateRange 日期范围](#daterange-日期范围)
  - [Currency 金额输入](#currency-金额输入)
  - [Render 自定义渲染](#render-自定义渲染)
- [FormItemOptions 配置](#formitemoptions-配置)
- [useForm Hook](#useform-hook)
- [工具函数](#工具函数)

## 导出列表

| 导出名称 | 类型 | 说明 |
|----------|------|------|
| `defineForm` | 函数 | 定义表单配置，支持泛型 |
| `FormRender` | 组件 | 表单渲染组件 |
| `FormRenderInstance` | 类型 | 组件实例类型 |
| `useForm` | Hook | 通过 ref 获取表单实例 |
| `createFormSource` | 工具函数 | 手动创建表单数据源 |
| `FormRenderResolver` | 工具函数 | unplugin-vue-components 解析器 |
| `FormItemsOptions` | 类型 | 表单配置数组类型 |
| `FormItemOptions` | 类型 | 表单项配置类型 |
| `DataRecord` | 类型 | 通用数据记录类型 |

## FormRender 组件

### Props

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `form` | `FormItemsOptions<T>` | - | **必填**，表单配置数组 |
| `value` | `Record<string, any>` | - | 初始表单数据（非响应式） |
| `modelValue` | `Record<string, any>` | - | 初始表单数据（支持 v-model） |
| `layout` | `'horizontal' \| 'vertical'` | `'horizontal'` | 表单布局 |
| `columns` | `number` | 自动计算 | 固定列数 |
| `minWidth` | `number` | `400` | 每列最小宽度（用于自动计算列数） |
| `name` | `string` | - | 表单 name 属性 |
| `id` | `string` | - | 表单 id 属性 |
| `collapsedMode` | `'append' \| 'dialog'` | `'append'` | 折叠模式 |
| `collapsedDialogColumns` | `number` | `2` | 弹窗模式的列数 |
| `showFormResult` | `boolean` | dialog 模式为 `true` | 显示已选条件标签 |
| `submitable` | `boolean` | `false` | 显示提交/取消按钮 |
| `searchable` | `boolean` | `false` | 显示搜索/重置按钮 |
| `resetable` | `boolean` | `true` | 显示重置按钮 |
| `footer` | `boolean` | `false` | 操作按钮使用底部样式 |
| `rowGap` | `number` | `6` | 行间距 |
| `colGap` | `number` | `12` | 列间距 |

### Events

| 事件 | 参数 | 说明 |
|------|------|------|
| `submit` | `formSource: Record<string, any>` | 表单提交时触发 |
| `cancel` | - | 点击取消按钮时触发 |
| `update:model-value` | `formSource: Record<string, any>` | 表单数据更新时触发 |

### Expose Methods

| 方法 | 参数 | 返回值 | 说明 |
|------|------|--------|------|
| `formSource` | - | `Ref<DataRecord>` | 响应式表单数据 |
| `updateFormField` | `(key: string, value: any)` | `void` | 更新单个字段 |
| `updateFormSource` | `(value: DataRecord)` | `void` | 更新整个表单 |
| `reset` | - | `void` | 重置表单 |
| `validate` | - | `Promise` | 验证表单 |

### Slots

| 插槽 | 说明 |
|------|------|
| `actions` | 自定义操作按钮 |

## 表单字段类型

### Input 输入框

```typescript
interface RenderInputItemOptions {
  placeholder?: string
  clearable?: boolean
  readonly?: boolean
  autoSubmit?: boolean
  type?: 'string' | 'number'
}
```

**使用示例：**

```typescript
{
  key: 'name',
  title: '姓名',
  render: r => r.input({ placeholder: '请输入姓名', clearable: true })
}

{
  key: 'age',
  title: '年龄',
  render: r => r.input({ type: 'number', placeholder: '请输入年龄' })
}

{
  key: 'keyword',
  title: '关键词',
  render: r => r.input({ autoSubmit: true, clearable: true })
}
```

### Textarea 文本域

```typescript
interface RenderTextareaItemOptions {
  placeholder?: string
  rows?: number
  resize?: 'none' | 'both' | 'horizontal' | 'vertical'
  autosize?: { minRows: number, maxRows: number }
  maxLength?: number
}
```

**使用示例：**

```typescript
{
  key: 'description',
  title: '描述',
  render: r => r.textarea({ placeholder: '请输入描述' })
}

{
  key: 'content',
  title: '内容',
  render: r => r.textarea({
    autosize: { minRows: 3, maxRows: 6 },
    maxLength: 500
  })
}
```

### Select 选择器

```typescript
interface RenderSelectItemOptions {
  placeholder?: string
  clearable?: boolean
  searchable?: boolean
  createable?: boolean
  options: SelectOptions | (() => SelectOptions) | (() => Promise<SelectOptions>) | Ref<SelectOptions>
  multiple?: boolean
  maxTagCount?: number
  default?: string | number | boolean
  autoSubmit?: boolean
  cache?: boolean
  onChange?: (value) => void
}

type SelectOptions = Map<string | number | boolean, string>
```

**使用示例：**

```typescript
// 静态选项
{
  key: 'status',
  title: '状态',
  render: r => r.select({
    options: new Map([['1', '启用'], ['0', '禁用']]),
    clearable: true
  })
}

// 多选
{
  key: 'tags',
  title: '标签',
  render: r => r.select({
    multiple: true,
    options: new Map([['vue', 'Vue'], ['react', 'React']])
  })
}

// 异步选项
{
  key: 'category',
  title: '分类',
  render: r => r.select({
    options: () => Promise.resolve(new Map([['a', '选项A']])),
    cache: true
  })
}

// 响应式选项
const options = ref(new Map([['a', '选项A']]))
{
  key: 'type',
  title: '类型',
  render: r => r.select({ options })
}
```

### TreeSelect 树选择

```typescript
interface RenderTreeSelectItemOptions {
  placeholder?: string
  clearable?: boolean
  searchable?: boolean
  fieldNames?: TreeFieldNames
  options: TreeNodeData[] | (() => ...) | Ref<...>
  multiple?: boolean
  maxTagCount?: number
  default?: string | number | boolean
  autoSubmit?: boolean
  cache?: boolean
  treeProps?: Partial<TreeProps>
  treeCheckStrictly?: boolean
  treeCheckedStrategy?: 'all' | 'parent' | 'child'
  slots?: Record<string, (data?: TreeNodeData) => JSX.Element>
}
```

**使用示例：**

```typescript
{
  key: 'department',
  title: '部门',
  render: r => r.treeSelect({
    options: [
      {
        key: '1',
        title: '技术部',
        children: [
          { key: '1-1', title: '前端组' },
          { key: '1-2', title: '后端组' }
        ]
      }
    ]
  })
}

// 自定义字段映射
{
  key: 'org',
  title: '组织',
  render: r => r.treeSelect({
    fieldNames: { key: 'id', title: 'name', children: 'children' },
    options: [{ id: '1', name: '组织A', children: [] }]
  })
}
```

### Cascader 级联选择

```typescript
interface RenderCascaderItemOptions {
  placeholder?: string
  clearable?: boolean
  searchable?: boolean
  pathMode?: boolean
  options: CascaderOption[] | (() => ...) | Ref<...>
  multiple?: boolean
  maxTagCount?: number
  default?: string | number | boolean
  autoSubmit?: boolean
  checkStrictly?: boolean
  triggerProps?: TriggerProps
  cache?: boolean
}
```

**使用示例：**

```typescript
{
  key: 'region',
  title: '地区',
  render: r => r.cascader({
    options: [
      {
        value: 'beijing',
        label: '北京',
        children: [
          { value: 'chaoyang', label: '朝阳区' },
          { value: 'haidian', label: '海淀区' }
        ]
      }
    ]
  })
}

// 路径模式
{
  key: 'address',
  title: '地址',
  render: r => r.cascader({
    pathMode: true,  // 返回路径数组 ['beijing', 'chaoyang']
    multiple: true,
    options: addressOptions
  })
}
```

### Radio 单选框

```typescript
interface RenderRadioItemOptions {
  options: RadioOptions | (() => RadioOptions) | Ref<RadioOptions>
  type?: 'radio' | 'button'
  size?: 'mini' | 'small' | 'medium' | 'large'
  default?: string | number
  autoSubmit?: boolean
  cache?: boolean
  onChange?: (value: string | number) => void
}

type RadioOptions = Map<string | number, string>
```

**使用示例：**

```typescript
{
  key: 'gender',
  title: '性别',
  render: r => r.radio({
    options: new Map([['male', '男'], ['female', '女']])
  })
}

// 按钮样式
{
  key: 'status',
  title: '状态',
  render: r => r.radio({
    type: 'button',
    size: 'large',
    options: new Map([['1', '启用'], ['0', '禁用']]),
    autoSubmit: true
  })
}
```

### Switch 开关

```typescript
interface RenderSwitchItemOptions {
  size?: 'small' | 'medium'
  openLabel?: string       // 默认: '是'
  closeLabel?: string      // 默认: '否'
  openValue?: string | number | boolean   // 默认: true
  closeValue?: string | number | boolean  // 默认: false
  default?: string | number | boolean
  autoSubmit?: boolean
}
```

**使用示例：**

```typescript
{
  key: 'enabled',
  title: '启用',
  default: false,
  render: r => r.switch()
}

// 自定义值和标签
{
  key: 'status',
  title: '状态',
  render: r => r.switch({
    openLabel: '开启',
    closeLabel: '关闭',
    openValue: 1,
    closeValue: 0
  })
}
```

### Date 日期选择

```typescript
interface RenderDateItemOptions {
  placeholder?: string
  clearable?: boolean
  disabledDate?: (value: string, date: Date) => boolean
  type?: 'date' | 'year' | 'quarter' | 'month' | 'week'
  valueFormat?: string
  labelFormat?: string
  shortcuts?: ShortcutType[]
  showTime?: boolean
  onChange?: (value: string | number | Date | undefined) => void
  autoSubmit?: boolean
}
```

**使用示例：**

```typescript
// 日期选择
{
  key: 'birthday',
  title: '出生日期',
  render: r => r.date({ type: 'date' })
}

// 日期时间选择
{
  key: 'createdAt',
  title: '创建时间',
  render: r => r.date({ showTime: true })
}

// 年/月/季度/周选择
{
  key: 'year',
  title: '年份',
  render: r => r.date({ type: 'year' })
}

// 禁用日期
{
  key: 'date',
  title: '日期',
  render: r => r.date({
    disabledDate: (value, date) => {
      return date > new Date()  // 禁用未来日期
    }
  })
}
```

### DateRange 日期范围

```typescript
interface RenderDateRangeItemOptions {
  placeholder?: string[]
  clearable?: boolean
  multiple?: boolean
  type?: 'date' | 'year' | 'quarter' | 'month' | 'week'
  valueFormat?: string       // 默认: 'YYYY-MM-DD HH:mm:ss'
  labelFormat?: string
  disabledDate?: (value: string[], date: Date) => boolean
  shortcuts?: ShortcutType[]
  onChange?: (value: string[] | undefined) => void
  autoSubmit?: boolean
}
```

**使用示例：**

```typescript
{
  key: 'dateRange',
  title: '日期范围',
  render: r => r.dateRange()
}

// 自定义格式
{
  key: 'dateRange',
  title: '日期范围',
  render: r => r.dateRange({
    valueFormat: 'YYYY-MM-DD',
    labelFormat: 'YYYY年MM月DD日',
    autoSubmit: true
  })
}

// 自定义快捷选项
{
  key: 'dateRange',
  title: '日期范围',
  render: r => r.dateRange({
    shortcuts: [
      {
        label: '最近7天',
        value: () => {
          const end = new Date()
          const start = new Date()
          start.setTime(start.getTime() - 7 * 24 * 3600 * 1000)
          return [start, end]
        }
      }
    ]
  })
}
```

### Currency 金额输入

```typescript
interface RenderCurrencyOptions {
  placeholder?: string
  clearable?: boolean
  readonly?: boolean
  prefix?: string | (() => JSX.Element)
  suffix?: string | (() => JSX.Element)
  thousands?: boolean     // 默认: true
  precision?: number
  inputUnit?: '分' | '元' | '万'   // 默认: '元'
  outputUnit?: '分' | '元' | '万'  // 默认: '元'
}
```

**使用示例：**

```typescript
{
  key: 'price',
  title: '价格',
  render: r => r.currency()
}

// 单位转换（分转元）
{
  key: 'amount',
  title: '金额',
  render: r => r.currency({
    inputUnit: '元',     // 输入时显示单位
    outputUnit: '分',    // 输出时转换为单位
    precision: 2
  })
}

// 千分位显示
{
  key: 'total',
  title: '总额',
  render: r => r.currency({
    thousands: true,
    suffix: '元'
  })
}
```

### Render 自定义渲染

```typescript
interface RenderInputItemOptions<T> {
  (record: T, form?: FormItemOptions<T>): JSX.Element
}
```

**使用示例：**

```typescript
{
  key: 'custom',
  title: '自定义字段',
  render: r => r.render((data, form) => {
    return (
      <div class="flex gap-2">
        <AInput v-model={data.custom} />
        <AButton>按钮</AButton>
      </div>
    )
  })
}
```

## FormItemOptions 配置

```typescript
interface FormItemOptions<T = Record<string, any>> {
  key: keyof T | string       // 字段键名
  title: string               // 字段标签
  default?: any | (() => any) | (() => Promise<any>)  // 默认值
  collapsed?: boolean         // 是否在折叠状态下隐藏
  group?: string | string[]   // 分组（用于 dialog 模式的 tab 分组）
  visiable?: boolean | ((record: T) => boolean)  // 条件显隐
  span?: number               // 网格跨列数
  hideLabel?: boolean         // 隐藏标签
  labelStyle?: CSSProperties  // 标签样式
  contentStyle?: CSSProperties // 内容样式
  rule?: FieldRule | FieldRule[]  // 验证规则
  mode?: 'component' | 'text' // 显示模式
  render?: FormItemRender<T>  // 渲染函数
}
```

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `key` | `string` | - | 字段键名，对应表单数据中的属性名 |
| `title` | `string` | - | 字段标签文本 |
| `default` | `any \| (() => any)` | - | 默认值，支持函数形式 |
| `collapsed` | `boolean` | `false` | 在折叠模式下隐藏此字段 |
| `group` | `string \| string[]` | - | 字段分组，用于弹窗模式的 tab 切换 |
| `visiable` | `boolean \| ((record) => boolean)` | `true` | 条件显隐，支持响应式函数 |
| `span` | `number` | `1` | 网格跨列数 |
| `hideLabel` | `boolean` | `false` | 隐藏字段标签 |
| `labelStyle` | `CSSProperties` | - | 标签自定义样式 |
| `contentStyle` | `CSSProperties` | - | 内容区域自定义样式 |
| `rule` | `FieldRule \| FieldRule[]` | - | 表单验证规则 |
| `mode` | `'component' \| 'text'` | `'component'` | 显示模式，text 模式用于只读展示 |
| `render` | `FormItemRender<T>` | - | 字段渲染函数 |

## useForm Hook

通过 `useForm` 获取表单实例的引用：

```typescript
import { useForm } from '@gopowerteam/form-render'

const form = useForm('formRef')

// 访问表单数据
console.log(form.value.formSource)

// 更新字段
form.value.updateFormField('name', '新值')

// 重置表单
form.value.reset()

// 验证表单
await form.value.validate()
```

## 工具函数

### createFormSource

手动创建表单数据源：

```typescript
import { createFormSource } from '@gopowerteam/form-render'

const form = defineForm([
  { key: 'name', title: '姓名', default: '默认名' },
  { key: 'age', title: '年龄', default: 18 }
])

// 创建响应式数据源
const [formSource, updateFormSource] = createFormSource(form, { name: '初始名' })

console.log(formSource.value)  // { name: '初始名', age: 18 }

// 更新数据
updateFormSource({ name: '新名字', age: 20 })
```

### FormRenderResolver

用于 `unplugin-vue-components` 自动导入：

```typescript
// vite.config.ts
import Components from 'unplugin-vue-components/vite'
import { FormRenderResolver } from '@gopowerteam/form-render'

export default {
  plugins: [
    Components({
      resolvers: [FormRenderResolver()]
    })
  ]
}
```
