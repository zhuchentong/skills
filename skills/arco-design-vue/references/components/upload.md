# Upload 上传组件

Upload 是常用的文件上传组件，支持多种上传方式和文件类型。

## 目录

- [基础用法](#基础用法)
- [上传类型](#上传类型)
- [文件限制](#文件限制)
- [自定义上传](#自定义上传)
- [图片上传](#图片上传)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单上传

```vue
<template>
  <a-upload action="/api/upload" />
</template>
```

### 带文件列表

```vue
<template>
  <a-upload 
    action="/api/upload"
    :file-list="fileList"
    @change="handleChange"
  />
</template>

<script setup lang="ts">
import type { FileItem } from '@arco-design/web-vue'

const fileList = ref<FileItem[]>([])

const handleChange = (fileList: FileItem[]) => {
  console.log('文件列表:', fileList)
}
</script>
```

### 拖拽上传

```vue
<template>
  <a-upload 
    action="/api/upload"
    draggable
  />
</template>
```

### 带标签的上传

```vue
<template>
  <a-form :model="form" layout="vertical">
    <a-form-item field="file" label="附件">
      <a-upload 
        action="/api/upload"
        :file-list="form.file"
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  file: []
})
</script>
```

## 上传类型

### 文本列表

```vue
<template>
  <a-upload 
    action="/api/upload"
    list-type="text"
  />
</template>
```

### 图片列表

```vue
<template>
  <a-upload 
    action="/api/upload"
    list-type="picture"
  />
</template>
```

### 图片卡片

```vue
<template>
  <a-upload 
    action="/api/upload"
    list-type="picture-card"
  />
</template>
```

### 不同尺寸

```vue
<template>
  <a-space direction="vertical">
    <a-upload size="mini" action="/api/upload" />
    <a-upload size="small" action="/api/upload" />
    <a-upload size="medium" action="/api/upload" />
    <a-upload size="large" action="/api/upload" />
  </a-space>
</template>
```

## 文件限制

### 限制文件类型

```vue
<template>
  <a-upload 
    action="/api/upload"
    accept=".jpg,.jpeg,.png,.gif"
  />
</template>
```

### 限制文件数量

```vue
<template>
  <a-upload 
    action="/api/upload"
    :limit="3"
  />
</template>
```

### 限制文件大小

```vue
<template>
  <a-upload 
    action="/api/upload"
    :custom-request="customRequest"
  />
</template>

<script setup lang="ts">
const customRequest = (option: any) => {
  const { fileItem, onSuccess, onError } = option
  
  // 限制文件大小为 5MB
  const maxSize = 5 * 1024 * 1024
  if (fileItem.file.size > maxSize) {
    onError(new Error('文件大小不能超过 5MB'))
    return
  }
  
  // 执行上传
  // ...
}
</script>
```

### 多文件上传

```vue
<template>
  <a-upload 
    action="/api/upload"
    multiple
  />
</template>
```

### 目录上传

```vue
<template>
  <a-upload 
    action="/api/upload"
    directory
  />
</template>
```

## 自定义上传

### 自定义请求

```vue
<template>
  <a-upload 
    :custom-request="customRequest"
  />
</template>

<script setup lang="ts">
const customRequest = (option: any) => {
  const { fileItem, onSuccess, onError, onProgress } = option
  
  // 创建 FormData
  const formData = new FormData()
  formData.append('file', fileItem.file as File)
  
  // 使用 axios 上传
  axios.post('/api/upload', formData, {
    onUploadProgress: (progressEvent) => {
      const percent = Math.round(
        (progressEvent.loaded * 100) / progressEvent.total
      )
      onProgress(percent, progressEvent)
    }
  })
    .then((response) => {
      onSuccess(response.data)
    })
    .catch((error) => {
      onError(error)
    })
}
</script>
```

### 上传前处理

```vue
<template>
  <a-upload 
    action="/api/upload"
    :auto-upload="false"
    @before-upload="beforeUpload"
  />
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const beforeUpload = (file: File) => {
  // 检查文件类型
  const isImage = file.type.startsWith('image/')
  if (!isImage) {
    Message.error('只能上传图片文件')
    return false
  }
  
  // 检查文件大小
  const maxSize = 2 * 1024 * 1024
  if (file.size > maxSize) {
    Message.error('图片大小不能超过 2MB')
    return false
  }
  
  return true
}
</script>
```

### 手动上传

```vue
<template>
  <div>
    <a-upload 
      ref="uploadRef"
      action="/api/upload"
      :auto-upload="false"
      :file-list="fileList"
    />
    <a-button 
      type="primary"
      @click="handleUpload"
    >
      开始上传
    </a-button>
  </div>
</template>

<script setup lang="ts">
import type { UploadInstance } from '@arco-design/web-vue'

const uploadRef = ref<UploadInstance>()
const fileList = ref([])

const handleUpload = () => {
  uploadRef.value?.submit()
}
</script>
```

## 图片上传

### 图片预览

```vue
<template>
  <a-upload 
    action="/api/upload"
    list-type="picture-card"
    :file-list="fileList"
    image-preview
  />
</template>
```

### 裁剪上传

```vue
<template>
  <a-upload 
    action="/api/upload"
    :custom-request="customRequest"
  >
    <template #upload-button>
      <a-button>选择图片并裁剪</a-button>
    </template>
  </a-upload>
</template>

<script setup lang="ts">
const customRequest = async (option: any) => {
  const { fileItem, onSuccess } = option
  
  // 这里可以集成图片裁剪库
  // 例如：cropperjs
  
  onSuccess()
}
</script>
```

### 图片压缩

```vue
<template>
  <a-upload 
    action="/api/upload"
    :custom-request="customRequest"
  />
</template>

<script setup lang="ts">
const customRequest = async (option: any) => {
  const { fileItem, onSuccess, onProgress } = option
  
  // 压缩图片
  const compressedFile = await compressImage(fileItem.file, {
    maxWidth: 1024,
    maxHeight: 1024,
    quality: 0.8
  })
  
  // 上传压缩后的图片
  const formData = new FormData()
  formData.append('file', compressedFile)
  
  await axios.post('/api/upload', formData, {
    onUploadProgress: (progressEvent) => {
      const percent = Math.round(
        (progressEvent.loaded * 100) / progressEvent.total
      )
      onProgress(percent, progressEvent)
    }
  })
  
  onSuccess()
}

const compressImage = (file: File, options: any) => {
  return new Promise((resolve) => {
    const canvas = document.createElement('canvas')
    const ctx = canvas.getContext('2d')
    const img = new Image()
    
    img.onload = () => {
      const { maxWidth, maxHeight, quality } = options
      
      let width = img.width
      let height = img.height
      
      if (width > maxWidth) {
        height = (height * maxWidth) / width
        width = maxWidth
      }
      
      if (height > maxHeight) {
        width = (width * maxHeight) / height
        height = maxHeight
      }
      
      canvas.width = width
      canvas.height = height
      ctx?.drawImage(img, 0, 0, width, height)
      
      canvas.toBlob(resolve, 'image/jpeg', quality)
    }
    
    img.src = URL.createObjectURL(file)
  })
}
</script>
```

## 最佳实践

### 1. 上传进度

```vue
<template>
  <a-upload 
    action="/api/upload"
    :file-list="fileList"
    @progress="handleProgress"
  />
</template>

<script setup lang="ts">
const handleProgress = (fileItem: any) => {
  console.log('上传进度:', fileItem.percent)
}
</script>
```

### 2. 上传成功

```vue
<template>
  <a-upload 
    action="/api/upload"
    @success="handleSuccess"
  />
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleSuccess = (fileItem: any) => {
  Message.success(`${fileItem.name} 上传成功`)
}
</script>
```

### 3. 上传失败

```vue
<template>
  <a-upload 
    action="/api/upload"
    @error="handleError"
  />
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleError = (fileItem: any) => {
  Message.error(`${fileItem.name} 上传失败`)
}
</script>
```

### 4. 删除文件

```vue
<template>
  <a-upload 
    action="/api/upload"
    :file-list="fileList"
    @remove="handleRemove"
  />
</template>

<script setup lang="ts">
const handleRemove = async (fileItem: any) => {
  try {
    await deleteFile(fileItem.response.id)
    return true
  } catch (error) {
    return false
  }
}
</script>
```

### 5. 表单验证

```vue
<template>
  <a-form :model="form" :rules="rules">
    <a-form-item field="file" label="附件">
      <a-upload 
        action="/api/upload"
        :file-list="form.file"
      />
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({ file: [] })
const rules = {
  file: [
    { required: true, message: '请上传附件' }
  ]
}
</script>
```

### 6. 响应式处理

```vue
<template>
  <a-upload 
    action="/api/upload"
    :file-list="fileList"
    @change="handleChange"
    @success="handleSuccess"
    @error="handleError"
    @remove="handleRemove"
  />
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'
import type { FileItem } from '@arco-design/web-vue'

const fileList = ref<FileItem[]>([])

const handleChange = (files: FileItem[]) => {
  fileList.value = files
}

const handleSuccess = (fileItem: FileItem) => {
  Message.success(`${fileItem.name} 上传成功`)
}

const handleError = (fileItem: FileItem) => {
  Message.error(`${fileItem.name} 上传失败`)
}

const handleRemove = async (fileItem: FileItem) => {
  try {
    await deleteFile(fileItem.response?.id)
    Message.success('删除成功')
    return true
  } catch (error) {
    Message.error('删除失败')
    return false
  }
}
</script>
```

## 常见问题

### 1. 跨域问题

**问题**: 上传请求跨域

**解决**: 配置服务器或使用代理

```typescript
// vite.config.ts
export default {
  server: {
    proxy: {
      '/api': {
        target: 'http://example.com',
        changeOrigin: true
      }
    }
  }
}
```

### 2. 文件大小限制

**问题**: 大文件上传失败

**解决**: 服务器端配置大小限制

```typescript
// Node.js Express 示例
app.use(express.json({ limit: '50mb' }))
app.use(express.urlencoded({ limit: '50mb', extended: true }))
```

### 3. 文件类型验证

**问题**: 文件类型验证不准确

**解决**: 使用 accept 属性和自定义验证

```vue
<template>
  <a-upload 
    action="/api/upload"
    accept="image/*"
    :before-upload="beforeUpload"
  />
</template>

<script setup lang="ts">
const beforeUpload = (file: File) => {
  const isImage = file.type.startsWith('image/')
  return isImage
}
</script>
```

### 4. 上传状态不同步

**问题**: fileList 和实际上传状态不同步

**解决**: 使用 @change 事件更新

```vue
<script setup lang="ts">
const fileList = ref([])

const handleChange = (files: FileItem[]) => {
  fileList.value = files
}
</script>

<template>
  <a-upload 
    :file-list="fileList"
    @change="handleChange"
  />
</template>
```

### 5. 预览图片不显示

**问题**: 图片预览无法显示

**解决**: 确保 url 字段正确

```vue
<script setup lang="ts">
const fileList = ref([
  {
    uid: '1',
    name: 'image.png',
    url: 'https://example.com/image.png',
    status: 'done'
  }
])
</script>

<template>
  <a-upload 
    :file-list="fileList"
    list-type="picture-card"
    image-preview
  />
</template>
```

## 完整示例

```vue
<template>
  <div class="upload-demo">
    <a-form :model="form" layout="vertical">
      <!-- 简单上传 -->
      <a-form-item label="简单上传">
        <a-upload 
          action="/api/upload"
          :file-list="form.simpleFiles"
          @change="(files) => form.simpleFiles = files"
        />
      </a-form-item>
      
      <!-- 图片上传 -->
      <a-form-item label="图片上传">
        <a-upload 
          action="/api/upload"
          list-type="picture-card"
          :file-list="form.imageFiles"
          accept="image/*"
          :limit="5"
          image-preview
          @change="(files) => form.imageFiles = files"
          @success="handleSuccess"
          @error="handleError"
        />
      </a-form-item>
      
      <!-- 拖拽上传 -->
      <a-form-item label="拖拽上传">
        <a-upload 
          action="/api/upload"
          draggable
          :file-list="form.dragFiles"
          @change="(files) => form.dragFiles = files"
        />
      </a-form-item>
      
      <!-- 手动上传 -->
      <a-form-item label="手动上传">
        <a-upload 
          ref="uploadRef"
          action="/api/upload"
          :auto-upload="false"
          :file-list="form.manualFiles"
          @change="(files) => form.manualFiles = files"
        />
        <a-button 
          type="primary"
          :disabled="form.manualFiles.length === 0"
          @click="handleManualUpload"
        >
          开始上传
        </a-button>
      </a-form-item>
      
      <!-- 自定义上传 -->
      <a-form-item label="自定义上传">
        <a-upload 
          :custom-request="customRequest"
          :file-list="form.customFiles"
          @change="(files) => form.customFiles = files"
        />
      </a-form-item>
      
      <a-form-item>
        <a-space>
          <a-button type="primary" @click="handleSubmit">提交</a-button>
          <a-button @click="handleReset">重置</a-button>
        </a-space>
      </a-form-item>
    </a-form>
  </div>
</template>

<script setup lang="ts">
import type { UploadInstance, FileItem } from '@arco-design/web-vue'
import { Message } from '@arco-design/web-vue'

const uploadRef = ref<UploadInstance>()

const form = reactive({
  simpleFiles: [] as FileItem[],
  imageFiles: [] as FileItem[],
  dragFiles: [] as FileItem[],
  manualFiles: [] as FileItem[],
  customFiles: [] as FileItem[]
})

const handleSuccess = (fileItem: FileItem) => {
  Message.success(`${fileItem.name} 上传成功`)
}

const handleError = (fileItem: FileItem) => {
  Message.error(`${fileItem.name} 上传失败`)
}

const handleManualUpload = () => {
  uploadRef.value?.submit()
}

const customRequest = async (option: any) => {
  const { fileItem, onSuccess, onError, onProgress } = option
  
  try {
    const formData = new FormData()
    formData.append('file', fileItem.file as File)
    
    const response = await axios.post('/api/upload', formData, {
      onUploadProgress: (progressEvent) => {
        const percent = Math.round(
          (progressEvent.loaded * 100) / progressEvent.total
        )
        onProgress(percent, progressEvent)
      }
    })
    
    onSuccess(response.data)
    Message.success('上传成功')
  } catch (error) {
    onError(error)
    Message.error('上传失败')
  }
}

const handleSubmit = () => {
  Message.success('提交成功')
  console.log('Form:', form)
}

const handleReset = () => {
  Object.assign(form, {
    simpleFiles: [],
    imageFiles: [],
    dragFiles: [],
    manualFiles: [],
    customFiles: []
  })
}
</script>

<style scoped>
.upload-demo {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/upload)
- [Upload API](https://arco.design/vue/component/upload#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/upload/interfaces.d.ts)
