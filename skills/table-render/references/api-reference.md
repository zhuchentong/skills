# Table Render API 速查表

## 目录

- [Props 速查](#props-速查)
- [Methods 速查](#methods-速查)
- [Events 速查](#events-速查)
- [Types 速查](#types-速查)

## Props 速查

### 必需 Props

| 属性 | 类型 | 说明 | 示例 |
|------|------|------|------|
| **rowKey** | `string` | 数据主键字段名 | `row-key="id"` |
| **columns** | `TableColumnsOptions<T>` | 列配置数组 | `:columns="columns"` |
| **dataLoad** | `(params: TableLoadParams) => void \| Promise` | 数据加载函数 | `:data-load="dataLoad"` |

### 数据 Props

| 属性 | 类型 | 默认值 | 说明 | 示例 |
|------|------|--------|------|------|
| **autoLoad** | `boolean` | `true` | 自动加载数据 | `:auto-load="false"` |
| **form** | `FormItemsOptions` | - | 搜索表单配置 | `:form="searchForm"` |
| **formOptions** | `TableFormSharedOptions` | - | 表单选项 | `:form-options="{ minWidth: 400 }"` |

### 交互 Props

| 属性 | 类型 | 默认值 | 说明 | 示例 |
|------|------|--------|------|------|
| **pageable** | `boolean \| 'client' \| 'server' \| object` | - | 分页配置 | `pageable` |
| **sortable** | `Record<string, 'asc' \| 'desc'>` | - | 排序配置 | `:sortable="{ name: 'asc' }"` |
| **selection** | `'radio' \| 'checkbox' \| object` | - | 行选择配置 | `selection="checkbox"` |
| **draggable** | `boolean` | `false` | 拖拽排序 | `draggable` |
| **exportable** | `boolean \| { filename: string }` | `false` | 导出配置 | `exportable` |
| **refreshable** | `boolean` | `false` | 显示刷新按钮 | `refreshable` |
| **collapsable** | `boolean` | `false` | 列折叠 | `collapsable` |

### 双向绑定 Props

| 属性 | 类型 | 说明 | 示例 |
|------|------|------|------|
| **radioKey** | `string \| number` | 单选 key | `v-model:radio-key="key"` |
| **radioRow** | `Record<string, any>` | 单选行数据 | `v-model:radio-row="row"` |
| **checkboxKeys** | `(string \| number)[]` | 多选 keys | `v-model:checkbox-keys="keys"` |
| **checkboxRows** | `Record<string, any>[]` | 多选行数据 | `v-model:checkbox-rows="rows"` |

### 样式 Props

| 属性 | 类型 | 默认值 | 说明 | 示例 |
|------|------|--------|------|------|
| **size** | `'mini' \| 'small' \| 'medium' \| 'large'` | `'large'` | 表格尺寸 | `size="small"` |
| **bordered** | `boolean` | `false` | 显示边框 | `bordered` |
| **stripe** | `boolean` | `true` | 斑马纹 | `:stripe="false"` |
| **hoverable** | `boolean` | `false` | 悬停效果 | `hoverable` |
| **height** | `number` | - | 固定高度 | `:height="600"` |
| **autoFill** | `boolean` | `false` | 自适应高度 | `auto-fill` |
| **rowClass** | `(record: any) => string` | - | 行样式类 | `:row-class="getRowClass"` |

### 性能 Props

| 属性 | 类型 | 默认值 | 说明 | 示例 |
|------|------|--------|------|------|
| **virtualList** | `boolean` | `false` | 虚拟滚动 | `virtual-list` |
| **grabbable** | `boolean` | `true` | 列宽拖拽 | `:grabbable="false"` |

### 其他 Props

| 属性 | 类型 | 默认值 | 说明 | 示例 |
|------|------|--------|------|------|
| **pagePosition** | `'top' \| 'bottom' \| 'all'` | `'all'` | 分页位置 | `page-position="bottom"` |
| **actionsPosition** | `'left' \| 'right'` | `'right'` | 工具栏位置 | `actions-position="left"` |
| **columnsGroups** | `ColumnsGroup[]` | `[]` | 列分组 | `:columns-groups="groups"` |
| **expandable** | `TableExpandable` | - | 展开行配置 | `:expandable="{ ... }"` |
| **alwayShowPagination** | `boolean` | `false` | 总是显示分页 | `alway-show-pagination` |

## Methods 速查

### 通过 `useTable` 获取实例

```typescript
const table = useTable('table')  // 参数是 ref 名称
```

### 数据操作方法

| 方法 | 参数 | 返回值 | 说明 | 示例 |
|------|------|--------|------|------|
| **reload** | `{ reset?: boolean }` | `Promise<void>` | 重新加载数据 | `table.value.reload()` |
| **tableSource** | - | `DataRecord[]` | 当前表格数据（只读） | `table.value.tableSource` |
| **formSource** | - | `DataRecord` | 当前表单数据（只读） | `table.value.formSource` |

### 预览和编辑方法

| 方法 | 参数 | 返回值 | 说明 | 示例 |
|------|------|--------|------|------|
| **preview** | `{ key?, record?, title?, mode? }` | `Promise<void>` | 预览数据 | `table.value.preview({ key: 1 })` |
| **edit** | `{ key?, record?, form, onSubmit, title?, mode? }` | `Promise<T>` | 编辑数据 | `table.value.edit({ key: 1, form, onSubmit })` |

### 导出方法

| 方法 | 参数 | 返回值 | 说明 | 示例 |
|------|------|--------|------|------|
| **export** | `{ columns?, source?, filename? }` | `void` | 导出数据 | `table.value.export({ filename: 'data.xlsx' })` |

### 选择方法

| 方法 | 参数 | 返回值 | 说明 | 示例 |
|------|------|--------|------|------|
| **resetSelection** | - | `void` | 重置选择状态 | `table.value.resetSelection()` |
| **reloadSelection** | - | `void` | 重新加载选择状态 | `table.value.reloadSelection()` |

### 其他方法

| 方法 | 参数 | 返回值 | 说明 | 示例 |
|------|------|--------|------|------|
| **reloadColumns** | - | `void` | 重新加载列配置 | `table.value.reloadColumns()` |
| **formInstance** | - | `FormRenderInstance` | 表单实例 | `table.value.formInstance` |

## Events 速查

| 事件名 | 参数 | 说明 | 示例 |
|--------|------|------|------|
| **change** | `(data: TableData[], extra: TableChangeExtra)` | 表格数据变化（排序、筛选、拖拽） | `@change="handleChange"` |
| **update:radio-key** | `(key: string \| number)` | 单选 key 变化 | `v-model:radio-key="key"` |
| **update:radio-row** | `(row: Record<string, any>)` | 单选行数据变化 | `v-model:radio-row="row"` |
| **update:checkbox-keys** | `(keys: (string \| number)[])` | 多选 keys 变化 | `v-model:checkbox-keys="keys"` |
| **update:checkbox-rows** | `(rows: Record<string, any>[])` | 多选行数据变化 | `v-model:checkbox-rows="rows"` |

## Types 速查

### TableColumnOptions

```typescript
interface TableColumnOptions<T> {
  key: string | keyof T          // 字段名（必需）
  title: string                   // 列标题（必需）
  index?: string                  // 数据索引路径
  width?: number | 'auto'         // 列宽度
  fixed?: 'left' | 'right'        // 固定列
  align?: 'left' | 'center' | 'right'
  render?: TableColumnRender<T>   // 列渲染器
  formatter?: (record: T) => string | number | Date | undefined
  ellipsis?: boolean
  sortable?: 'asc' | 'desc'
  form?: boolean | FormItemOptions
  collapsed?: boolean
  visiable?: boolean | (() => boolean)
  exportable?: ExportColumnOptions | boolean
  extraProps?: Partial<TableColumnData>
}
```

### TableLoadParams

```typescript
interface TableLoadParams {
  form: DataRecord                          // 搜索表单数据
  page?: PageableOptions & RequestPlugin   // 分页信息
  sort?: SortableOptions & RequestPlugin   // 排序信息
  update: (data: DataRecord[]) => void     // 更新数据的函数
}
```

### PageableOptions

```typescript
interface PageableOptions {
  pageIndex: number      // 当前页码
  pageSize: number       // 每页条数
  pageSizeOpts: number[] // 每页条数选项
  pageLayouts: Array<...> // 分页布局
  total: number          // 总数
  reset: () => void      // 重置函数
}
```

### SelectionOptions

```typescript
interface SelectionOptions {
  type: 'radio' | 'checkbox'
  width?: number
  title?: string
  fixed?: boolean
  selectable?: (record: any) => boolean
}
```
