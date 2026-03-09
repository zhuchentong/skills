# Table Render 列渲染器

## 目录

- [文本渲染器 (text)](#文本渲染器-text)
- [字典渲染器 (dict)](#字典渲染器-dict)
- [标签渲染器 (tag)](#标签渲染器-tag)
- [电话渲染器 (phone)](#电话渲染器-phone)
- [图片渲染器 (image)](#图片渲染器-image)
- [货币渲染器 (currency)](#货币渲染器-currency)
- [日期渲染器 (date)](#日期渲染器-date)
- [进度条渲染器 (progress)](#进度条渲染器-progress)
- [序号渲染器 (serial)](#序号渲染器-serial)
- [按钮渲染器 (button)](#按钮渲染器-button)
- [下拉菜单渲染器 (dropdown)](#下拉菜单渲染器-dropdown)
- [自定义渲染器 (render)](#自定义渲染器-render)

## 文本渲染器 (text)

基础文本显示，支持自定义内容和样式。

### 基础用法

```typescript
{
  key: 'name',
  title: '姓名',
  render: r => r.text()
}
```

### 自定义内容

```typescript
{
  key: 'fullName',
  title: '全名',
  render: r => r.text({
    content: record => `${record.firstName} ${record.lastName}`
  })
}
```

### 自定义样式

```typescript
{
  key: 'status',
  title: '状态',
  render: r => r.text({
    color: record => record.status === 'active' ? 'green' : 'red',
    size: record => record.important ? 16 : 14
  })
}
```

### API

```typescript
interface TextColumnOptions<T> {
  content?: string | ((record: T) => string | number | undefined) // 内容
  color?: string | ((record: T) => string)                        // 颜色
  size?: string | number | ((record: T) => string | number)      // 字号
}
```

## 字典渲染器 (dict)

将数据值映射为可读文本，支持标签显示。

### 基础用法

```typescript
{
  key: 'status',
  title: '状态',
  render: r => r.dict({
    dict: new Map([
      ['active', '启用'],
      ['inactive', '禁用']
    ])
  })
}
```

### 标签模式

```typescript
{
  key: 'status',
  title: '状态',
  render: r => r.dict({
    dict: new Map([
      ['active', '启用'],
      ['inactive', '禁用']
    ]),
    tag: 'success' // 或 true
  })
}
```

### 标签颜色

```typescript
{
  key: 'level',
  title: '等级',
  render: r => r.dict({
    dict: new Map([
      ['high', '高'],
      ['medium', '中'],
      ['low', '低']
    ]),
    tag: 'warning' // success | warning | error
  })
}
```

### API

```typescript
type DictColumnOptions = 
  | Map<string | number | boolean, string | number | boolean>
  | {
      dict: Map<string | number | boolean, string | number | boolean>
      tag: boolean | 'success' | 'warning' | 'error'
    }
```

## 标签渲染器 (tag)

显示多个标签，支持自定义样式。

### 基础用法

```typescript
{
  key: 'tags',
  title: '标签',
  render: r => r.tag({
    formatter: record => record.tags // 返回字符串数组
  })
}
```

### 自定义颜色

```typescript
{
  key: 'skills',
  title: '技能',
  render: r => r.tag({
    formatter: record => record.skills,
    textColors: ['#F87335', '#1890FF', '#52C41A'],
    backgroundColors: ['#FFF4E8', '#E6F7FF', '#F6FFED'],
    border: true,
    radius: 4
  })
}
```

### 限制显示数量

```typescript
{
  key: 'tags',
  title: '标签',
  render: r => r.tag({
    formatter: record => record.tags,
    maxCount: 3 // 最多显示3个，超出显示...
  })
}
```

### API

```typescript
interface TagColumnOptions<T> {
  formatter?: (record: T) => string[]                    // 格式化函数
  textColors?: string[] | ((tag: any, index: number) => string) // 文本颜色
  backgroundColors?: string[] | ((tag: any, index: number) => string) // 背景色
  border?: boolean                                       // 是否显示边框
  radius?: number                                        // 圆角
  maxCount?: number                                      // 最大显示数量
  minWidth?: number                                      // 最小宽度
}
```

## 电话渲染器 (phone)

格式化显示电话号码，支持脱敏、复制、拨号等功能。

### 基础用法

```typescript
{
  key: 'phone',
  title: '手机号',
  render: r => r.phone()
}
```

### 脱敏显示

```typescript
{
  key: 'phone',
  title: '手机号',
  render: r => r.phone({
    safe: true,           // 脱敏显示：180****1234
    allowPreview: true,   // 允许查看完整号码
    allowCopy: true,      // 允许复制
    allowDial: true       // 允许拨号
  })
}
```

### 自定义分隔符

```typescript
{
  key: 'phone',
  title: '手机号',
  render: r => r.phone({
    separator: '-' // 180-1234-5678
  })
}
```

### API

```typescript
interface PhoneColumnOptions {
  safe?: boolean              // 脱敏模式
  allowPreview?: boolean      // 允许预览完整号码
  allowDial?: boolean         // 允许拨号
  allowCopy?: boolean         // 允许复制
  separator?: string          // 分隔符
  onDial?: (phone: string) => void // 拨号回调
}
```

## 图片渲染器 (image)

显示图片，支持预览和自定义尺寸。

### 基础用法

```typescript
{
  key: 'avatar',
  title: '头像',
  render: r => r.image({
    preview: true,
    size: 50
  })
}
```

### 自定义尺寸

```typescript
{
  key: 'thumbnail',
  title: '缩略图',
  render: r => r.image({
    width: '100px',
    height: '80px',
    radius: '4px',
    preview: true
  })
}
```

### 图片转换

```typescript
{
  key: 'imageKey',
  title: '图片',
  render: r => r.image({
    size: 100,
    preview: true,
    parse: async (key, record) => {
      // 异步获取图片URL
      const url = await fetchImageUrl(key)
      return url
    }
  })
}
```

### API

```typescript
interface ImageColumnOptions<T> {
  width?: string                                    // 宽度
  height?: string                                   // 高度
  size?: number                                     // 尺寸（宽高相等）
  radius?: string                                   // 圆角
  preview?: boolean                                 // 是否支持预览
  rotate?: number                                   // 旋转角度
  parse?: (key: string, record: T) => Promise<string> | string // 图片URL转换
}
```

## 货币渲染器 (currency)

格式化显示货币金额，支持单位转换和千分位。

### 基础用法

```typescript
{
  key: 'price',
  title: '价格',
  render: r => r.currency()
}
```

### 单位转换

```typescript
{
  key: 'amount',
  title: '金额',
  render: r => r.currency({
    inputUnit: '分',      // 输入单位：分
    outputUnit: '元',     // 输出单位：元
    precision: 2,         // 精度
    thousands: true       // 千分位显示
  })
}
```

### 自定义前后缀

```typescript
{
  key: 'price',
  title: '价格',
  render: r => r.currency({
    prefix: '¥',
    suffix: '元',
    precision: 2
  })
}
```

### 特殊值处理

```typescript
{
  key: 'balance',
  title: '余额',
  render: r => r.currency({
    zeroString: '-',      // 值为0时显示
    nullString: 'N/A'     // 值为null时显示
  })
}
```

### API

```typescript
interface CurrencyColumnOptions {
  prefix?: string | (() => JSX.Element)    // 前缀
  suffix?: string | (() => JSX.Element)    // 后缀
  precision?: number                       // 精度
  inputUnit?: '分' | '元' | '万'           // 输入单位
  outputUnit?: '分' | '元' | '万'          // 输出单位
  thousands?: boolean                      // 千分位显示
  zeroString?: string                      // 值为0时的显示文本
  nullString?: string                      // 值为null时的显示文本
}
```

## 日期渲染器 (date)

格式化显示日期时间。

### 基础用法

```typescript
{
  key: 'createdAt',
  title: '创建时间',
  render: r => r.date()
}
```

### 预设格式

```typescript
{
  key: 'createdAt',
  title: '创建时间',
  render: r => r.date({
    format: 'datetime' // date | datetime | time | week
  })
}
```

### 自定义格式

```typescript
{
  key: 'birthday',
  title: '生日',
  render: r => r.date({
    format: () => 'YYYY年MM月DD日'
  })
}
```

### API

```typescript
interface DateColumnOptions {
  format?: 'date' | 'datetime' | 'time' | 'week' | (() => string)
}
```

## 进度条渲染器 (progress)

显示进度条。

### 基础用法

```typescript
{
  key: 'progress',
  title: '进度',
  render: r => r.progress()
}
```

### 自定义样式

```typescript
{
  key: 'completion',
  title: '完成度',
  render: r => r.progress({
    showText: true,              // 显示百分比文本
    backgroundColor: '#f0f0f0',  // 背景色
    foregroundColor: '#52c41a',  // 前景色
    textColor: '#333',           // 文本颜色
    precision: 1                 // 精度
  })
}
```

### 自定义计算

```typescript
{
  key: 'task',
  title: '任务进度',
  render: r => r.progress({
    format: (record) => {
      return record.completed / record.total
    }
  })
}
```

### API

```typescript
interface ProgressColumnOptions {
  showText?: boolean                      // 是否显示文本
  backgroundColor?: string                // 背景色
  foregroundColor?: string                // 前景色
  textColor?: string                      // 文本颜色
  precision?: number                      // 精度
  format?: (value: DataRecord) => number  // 格式化函数
}
```

## 序号渲染器 (serial)

显示行序号。

### 基础用法

```typescript
{
  key: 'serial',
  title: '序号',
  width: 80,
  render: r => r.serial()
}
```

### 自定义样式

```typescript
{
  key: 'serial',
  title: '序号',
  render: r => r.serial({
    color: '#1890ff',
    weight: 'bold' // bold | normal | lighter | bolder
  })
}
```

### API

```typescript
interface SerialColumnOptions<T> {
  color?: string | ((record: T) => string)
  weight?: 'bold' | 'normal' | 'lighter' | 'bolder'
}
```

## 按钮渲染器 (button)

显示操作按钮。

### 基础用法

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.button([
    {
      content: '编辑',
      onClick: (record) => {
        console.log('编辑', record)
      }
    },
    {
      content: '删除',
      type: 'primary',
      onClick: (record) => {
        console.log('删除', record)
      }
    }
  ])
}
```

### 确认对话框

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.button([
    {
      content: '删除',
      confirm: true,
      confirmText: '确定要删除吗？',
      onClick: async (record) => {
        await deleteRecord(record.id)
      }
    }
  ])
}
```

### 自动刷新

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.button([
    {
      content: '删除',
      confirm: true,
      autoReload: true, // 操作成功后自动刷新表格
      onClick: async (record) => {
        await deleteRecord(record.id)
      }
    }
  ])
}
```

### 条件显示

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.button([
    {
      content: '编辑',
      visiable: (record) => record.editable,
      onClick: (record) => { }
    },
    {
      content: '删除',
      disabled: (record) => record.deletable === false,
      onClick: (record) => { }
    }
  ])
}
```

### API

```typescript
interface RenderSingleButtonColumnOptions<T> {
  content?: string | ((record: T) => string | number | undefined) // 按钮文本
  onClick?: (record: T) => Promise<void> | void                   // 点击事件
  autoReload?: boolean                                            // 自动刷新
  type?: 'primary' | 'secondary' | 'outline' | 'dashed' | 'text' // 按钮类型
  shape?: 'square' | 'round' | 'circle'                          // 按钮形状
  visiable?: boolean | ((record: T) => boolean)                  // 是否显示
  disabled?: boolean | ((record: T) => boolean)                  // 是否禁用
  confirm?: boolean                                               // 是否显示确认框
  confirmText?: string                                            // 确认框文本
  icon?: (record: T) => JSX.Element                              // 图标
}
```

## 下拉菜单渲染器 (dropdown)

显示下拉菜单操作。

### 基础用法

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.dropdown({
    content: '更多操作',
    options: [
      {
        content: '查看',
        onClick: (record) => {
          console.log('查看', record)
        }
      },
      {
        content: '编辑',
        onClick: (record) => {
          console.log('编辑', record)
        }
      }
    ]
  })
}
```

### 确认对话框

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.dropdown({
    content: '操作',
    options: [
      {
        content: '删除',
        confirm: true,
        confirmText: '确定要删除吗？',
        onClick: async (record) => {
          await deleteRecord(record.id)
        }
      }
    ]
  })
}
```

### 条件显示

```typescript
{
  key: 'actions',
  title: '操作',
  render: r => r.dropdown({
    content: '操作',
    options: [
      {
        content: '审核',
        visiable: (record) => record.status === 'pending',
        onClick: (record) => { }
      },
      {
        content: '发布',
        visiable: (record) => record.status === 'draft',
        disabled: (record) => !record.canPublish,
        onClick: (record) => { }
      }
    ]
  })
}
```

### API

```typescript
interface DropdownColumnOptions<T> {
  trigger?: TriggerEvent                        // 触发方式
  content?: string                              // 按钮文本
  options: DropdownOptionItemOptions<T>[]       // 菜单选项
}

interface DropdownOptionItemOptions<T> {
  content: string | ((record: T) => string | number | undefined) // 菜单项文本
  onClick: (record: T) => Promise<void> | void                   // 点击事件
  visiable?: boolean | ((record: T) => boolean)                 // 是否显示
  disabled?: boolean | ((record: T) => boolean)                 // 是否禁用
  confirm?: boolean                                              // 是否显示确认框
  confirmText?: string                                           // 确认框文本
}
```

## 自定义渲染器 (render)

完全自定义列渲染。

### 基础用法

```tsx
{
  key: 'custom',
  title: '自定义',
  render: r => r.render((record) => {
    return (
      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
        <img src={record.avatar} style={{ width: 30, height: 30, borderRadius: '50%' }} />
        <div>
          <div style={{ fontWeight: 'bold' }}>{record.name}</div>
          <div style={{ fontSize: 12, color: '#999' }}>{record.email}</div>
        </div>
      </div>
    )
  })
}
```
