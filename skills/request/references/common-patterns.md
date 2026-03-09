# 常见使用模式

## 分页查询

```typescript
import { useRequest } from 'virtual:request'
import { PageService } from '@/bootstrap/extends/http/page.service'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const page = new PageService(1, 10)

async function loadEmployees() {
  const result = await employeeService.queryEmployee({}, [page])
  
  console.log('当前页数据:', result.content)
  console.log('总数:', page.total)
  console.log('当前页:', page.pageIndex)
}

// 下一页
page.pageIndex++
await loadEmployees()

// 重置到第一页
page.reset()
await loadEmployees()
```

## 分页 + 排序 + 加载状态

```typescript
import { useRequest } from 'virtual:request'
import { PageService } from '@/bootstrap/extends/http/page.service'
import { SortService } from '@/bootstrap/extends/http/sort.service'
import { LoadingService } from '@/bootstrap/extends/http/loading.service'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const page = new PageService(1, 20)
const sort = new SortService({ createTime: 'desc' })
const loading = new LoadingService({ showLoading: true })

const result = await employeeService.queryEmployee(
  { name: '张三' },
  [page, sort, loading],
)
```

## 表格数据加载

```typescript
import { useRequest } from 'virtual:request'
import { PageService } from '@/bootstrap/extends/http/page.service'
import { SortService } from '@/bootstrap/extends/http/sort.service'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)
const page = new PageService(1, 10)
const sort = new SortService()

const onTableLoad = defineTableLoad(({ form, page, sort, update }) =>
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!)),
)
```

## 文件上传

```typescript
import { useRequest } from 'virtual:request'

const cosService = useRequest(({ FileService }) => FileService.COSService)

async function uploadFile(file: File, bucketName: string) {
  // 1. 获取上传 URL
  const { url } = await cosService.createUploadUrl(bucketName, {})
  
  // 2. 使用 XHR 上传
  const urlObject = new URL(url!)
  
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest()
    
    xhr.onload = () => {
      if (xhr.status >= 200 && xhr.status < 300) {
        resolve({
          key: urlObject.pathname.split('/').pop(),
          url: `${urlObject.origin}${urlObject.pathname}`,
        })
      }
      else {
        reject(new Error(xhr.responseText))
      }
    }
    
    xhr.onerror = reject
    xhr.open('PUT', url, true)
    xhr.send(file)
  })
}
```

## 获取私有桶临时 URL

```typescript
import { useRequest } from 'virtual:request'

const cosService = useRequest(({ FileService }) => FileService.COSService)

async function getImageUrl(objectKey: string, bucketName: string) {
  const { url } = await cosService.generatePresignedUrl(bucketName, objectKey)
  return url
}
```

## 并发请求

```typescript
import { useRequest } from 'virtual:request'

const departmentService = useRequest(({ DsoService }) => DsoService.DepartmentService)
const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)
const roleService = useRequest(({ DsoService }) => DsoService.AppRoleService)
const cosService = useRequest(({ FileService }) => FileService.COSService)

// 多个独立请求并行执行
const [departments, employees, roles] = await Promise.all([
  departmentService.getAllDepartment(),
  employeeService.queryEmployee({ page: 0, size: 10 }),
  roleService.getAllRoles(),
])

// 批量获取
const urls = await Promise.all(
  objectKeys.map(key => cosService.generatePresignedUrl(bucket, key)),
)
```

## 错误处理

```typescript
import { useRequest } from 'virtual:request'
import { Message } from '@arco-design/web-vue'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

// try-catch 方式
async function loadData() {
  try {
    const data = await employeeService.queryEmployee({ name: '张三' })
    return data
  }
  catch (error) {
    const message = error instanceof Error ? error.message : '请求失败'
    Message.error(message)
    throw error
  }
}

// Promise 链式调用
employeeService.queryEmployee({ name: '张三' })
  .then(data => console.log(data))
  .catch(error => Message.error(error.message))
```

## 动态参数注入

```typescript
import { useRequest } from 'virtual:request'
import { ParamsService } from '@/bootstrap/extends/http/params.service'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

// 根据条件注入不同参数
function buildParams(branchId?: string) {
  const plugins = []
  
  if (branchId) {
    plugins.push(new ParamsService({ branchId }))
  }
  
  return plugins
}

const result = await employeeService.queryEmployee({}, buildParams('123'))
```

## 条件查询

```typescript
import { useRequest } from 'virtual:request'

const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

// 构建查询参数
const queryParams = {
  name: searchName.value || undefined,
  branchId: selectedBranch.value || undefined,
  employeeStatus: status.value || undefined,
}

// 过滤空值
const filteredParams = Object.fromEntries(
  Object.entries(queryParams).filter(([_, v]) => v !== undefined),
)

const result = await employeeService.queryEmployee(filteredParams)
```

## 图片预览（私有桶）

```typescript
import { useRequest } from 'virtual:request'

const cosService = useRequest(({ FileService }) => FileService.COSService)
const imagePreview = useImagePreview()

async function previewImage(objectKey: string) {
  const { url } = await cosService.generatePresignedUrl('private-bucket', objectKey)
  
  imagePreview.open({
    current: objectKey,
    files: [objectKey],
    bucket: 'private',
  })
}
```

## 导出/下载文件

```typescript
import { useRequest } from 'virtual:request'

const fileService = useRequest(({ FileService }) => FileService.FileService)

// 方式1: 使用返回的 URL 直接下载
async function downloadFile(fileId: string) {
  const { url } = await fileService.getDownloadUrl(fileId)
  window.open(url, '_blank')
}

// 方式2: Blob 下载
async function downloadAsBlob(url: string, filename: string) {
  const response = await fetch(url)
  const blob = await response.blob()
  
  const link = document.createElement('a')
  link.href = URL.createObjectURL(blob)
  link.download = filename
  link.click()
  URL.revokeObjectURL(link.href)
}
```

## 组合多个服务

```typescript
import { useRequest } from 'virtual:request'

// 在组件或 composable 中一次性获取多个服务
const [employeeService, departmentService, authService] = useRequest(
  ({ DsoService }) => DsoService.EmployeeService,
  ({ DsoService }) => DsoService.DepartmentService,
  ({ DsoService }) => DsoService.AuthService,
)

// 跨服务调用
async function getEmployeeWithDepartment(employeeId: string) {
  const employee = await employeeService.queryEmployeeById([employeeId])
  const department = await departmentService.getDepartment(employee[0].mainDepartmentId!)
  return { employee: employee[0], department }
}
```
