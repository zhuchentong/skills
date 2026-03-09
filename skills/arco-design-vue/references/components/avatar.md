# Avatar 头像

用于展示用户头像。

## 何时使用

- 在页面中展示用户信息。
- 用作头像，可以展示图片、图标或字符。

## 代码示例

### 基础用法

基础的头像使用。

```vue
<template>
  <a-space>
    <a-avatar :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <a-avatar :style="{ backgroundColor: '#14c9c9' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <a-avatar :style="{ backgroundColor: '#00b42a' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-space>
</template>
```

### 图片头像

使用图片作为头像。

```vue
<template>
  <a-space>
    <a-avatar :image-url="'https://example.com/avatar.jpg'" />
    <a-avatar>
      <img src="https://example.com/avatar.jpg" alt="avatar" />
    </a-avatar>
  </a-space>
</template>
```

### 字符头像

使用字符作为头像。

```vue
<template>
  <a-space>
    <a-avatar :style="{ backgroundColor: '#3370ff' }">张</a-avatar>
    <a-avatar :style="{ backgroundColor: '#14c9c9' }">李</a-avatar>
    <a-avatar :style="{ backgroundColor: '#00b42a' }">王</a-avatar>
    <a-avatar :style="{ backgroundColor: '#ff7d00' }">赵</a-avatar>
  </a-space>
</template>
```

### 尺寸

不同尺寸的头像。

```vue
<template>
  <a-space align="center">
    <a-avatar :size="28" :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <a-avatar :size="32" :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <a-avatar :size="40" :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <a-avatar :size="64" :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-space>
</template>
```

### 形状

圆形和方形。

```vue
<template>
  <a-space>
    <a-avatar shape="circle" :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
    <a-avatar shape="square" :style="{ backgroundColor: '#3370ff' }">
      <i class="icon-park-outline:user" />
    </a-avatar>
  </a-space>
</template>
```

### 头像组

使用 `a-avatar-group` 展示头像组。

```vue
<template>
  <a-avatar-group :size="40">
    <a-avatar :style="{ backgroundColor: '#3370ff' }">张</a-avatar>
    <a-avatar :style="{ backgroundColor: '#14c9c9' }">李</a-avatar>
    <a-avatar :style="{ backgroundColor: '#00b42a' }">王</a-avatar>
    <a-avatar :style="{ backgroundColor: '#ff7d00' }">赵</a-avatar>
    <a-avatar :style="{ backgroundColor: '#f53f3f' }">+3</a-avatar>
  </a-avatar-group>
</template>
```

### 带徽标的头像

带徽标的头像。

```vue
<template>
  <a-space>
    <a-badge :count="5">
      <a-avatar :style="{ backgroundColor: '#3370ff' }">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
    <a-badge dot>
      <a-avatar :style="{ backgroundColor: '#3370ff' }">
        <i class="icon-park-outline:user" />
      </a-avatar>
    </a-badge>
  </a-space>
</template>
```

### 可点击头像

可点击的头像。

```vue
<script setup lang="ts">
function handleClick() {
  Message.info('点击了头像')
}
</script>

<template>
  <a-avatar
    :style="{ backgroundColor: '#3370ff', cursor: 'pointer' }"
    @click="handleClick"
  >
    <i class="icon-park-outline:user" />
  </a-avatar>
</template>
```

### 头像组合

头像组合展示。

```vue
<script setup lang="ts">
const users = $ref([
  { id: 1, name: '张三', color: '#3370ff' },
  { id: 2, name: '李四', color: '#14c9c9' },
  { id: 3, name: '王五', color: '#00b42a' },
  { id: 4, name: '赵六', color: '#ff7d00' },
])
</script>

<template>
  <div class="flex items-center">
    <a-avatar-group :size="32" :max-count="3">
      <a-tooltip
        v-for="user in users"
        :key="user.id"
        :content="user.name"
      >
        <a-avatar :style="{ backgroundColor: user.color }">
          {{ user.name[0] }}
        </a-avatar>
      </a-tooltip>
    </a-avatar-group>
  </div>
</template>
```

## API

### Avatar Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| shape | 形状 | `'circle' \| 'square'` | `'circle'` |
| size | 尺寸 | `'mini' \| 'small' \| 'medium' \| 'large' \| number` | `40` |
| auto-fix-font-size | 自动根据头像尺寸调整字体大小 | `boolean` | `true` |
| image-url | 图片地址 | `string` | `-` |
| trigger-type | 可点击时的响应区域 | `'button' \| 'mask'` | `'button'` |
| trigger-icon-style | 触发图标的样式 | `CSSProperties` | `-` |

### Avatar Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| click | 点击头像时触发 | ev: `Event` |

### Avatar Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| default | 头像内容 | - |
| trigger-icon | 触发图标 | - |

### AvatarGroup Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| size | 头像尺寸 | `'mini' \| 'small' \| 'medium' \| 'large' \| number` | `40` |
| shape | 头像形状 | `'circle' \| 'square'` | `'circle'` |
| auto-fix-font-size | 自动根据头像尺寸调整字体大小 | `boolean` | `true` |
| max-count | 最多显示的头像数量 | `number` | `-` |
| z-index-ascend | 头像 z-index 递增 | `boolean` | `false` |

## 最佳实践

### 1. 用户信息展示

```vue
<script setup lang="ts">
const user = $ref({
  name: '张三',
  email: 'zhangsan@example.com',
  department: '技术部',
  avatar: '',
})

function getAvatarColor(name: string) {
  const colors = ['#3370ff', '#14c9c9', '#00b42a', '#ff7d00', '#f53f3f']
  const index = name.charCodeAt(0) % colors.length
  return colors[index]
}
</script>

<template>
  <a-space>
    <a-avatar :style="{ backgroundColor: getAvatarColor(user.name) }">
      {{ user.name[0] }}
    </a-avatar>
    <div>
      <div class="font-medium">{{ user.name }}</div>
      <div class="text-sm text-gray-500">{{ user.department }}</div>
    </div>
  </a-space>
</template>
```

### 2. 用户列表

```vue
<script setup lang="ts">
const users = $ref([
  { id: 1, name: '张三', online: true },
  { id: 2, name: '李四', online: false },
  { id: 3, name: '王五', online: true },
])

function getAvatarColor(name: string) {
  const colors = ['#3370ff', '#14c9c9', '#00b42a', '#ff7d00', '#f53f3f']
  const index = name.charCodeAt(0) % colors.length
  return colors[index]
}
</script>

<template>
  <a-list>
    <a-list-item v-for="user in users" :key="user.id">
      <a-space>
        <a-badge
          :dot="true"
          :dot-style="{
            background: user.online ? '#00b42a' : '#c9cdd4',
          }"
          :offset="[-5, 25]"
        >
          <a-avatar :style="{ backgroundColor: getAvatarColor(user.name) }">
            {{ user.name[0] }}
          </a-avatar>
        </a-badge>
        <span>{{ user.name }}</span>
      </a-space>
    </a-list-item>
  </a-list>
</template>
```

### 3. 评论头像

```vue
<script setup lang="ts">
const comments = $ref([
  {
    id: 1,
    user: { name: '张三', avatar: '' },
    content: '这是一条评论',
    time: '2 小时前',
  },
])
</script>

<template>
  <div v-for="comment in comments" :key="comment.id" class="flex gap-3">
    <a-avatar :style="{ backgroundColor: '#3370ff' }">
      {{ comment.user.name[0] }}
    </a-avatar>
    <div class="flex-1">
      <div class="flex items-center gap-2 mb-1">
        <span class="font-medium">{{ comment.user.name }}</span>
        <span class="text-sm text-gray-500">{{ comment.time }}</span>
      </div>
      <div>{{ comment.content }}</div>
    </div>
  </div>
</template>
```

### 4. 用户选择器

```vue
<script setup lang="ts">
const selectedUsers = $ref<string[]>([])

const users = $ref([
  { id: '1', name: '张三' },
  { id: '2', name: '李四' },
  { id: '3', name: '王五' },
])

function toggleUser(userId: string) {
  const index = selectedUsers.indexOf(userId)
  if (index > -1) {
    selectedUsers.splice(index, 1)
  }
  else {
    selectedUsers.push(userId)
  }
}
</script>

<template>
  <a-space wrap>
    <a-tooltip
      v-for="user in users"
      :key="user.id"
      :content="user.name"
    >
      <a-avatar
        :style="{
          backgroundColor: selectedUsers.includes(user.id)
            ? '#3370ff'
            : '#c9cdd4',
          cursor: 'pointer',
        }"
        @click="toggleUser(user.id)"
      >
        {{ user.name[0] }}
      </a-avatar>
    </a-tooltip>
  </a-space>
</template>
```

## 常见问题

### 1. 如何根据用户名生成不同颜色？

```vue
<script setup lang="ts">
function getAvatarColor(name: string) {
  const colors = [
    '#3370ff',
    '#14c9c9',
    '#00b42a',
    '#ff7d00',
    '#f53f3f',
    '#722ed1',
  ]
  // 使用字符编码计算颜色索引
  const index = name.split('').reduce((acc, char) => acc + char.charCodeAt(0), 0) % colors.length
  return colors[index]
}
</script>

<template>
  <a-avatar :style="{ backgroundColor: getAvatarColor('张三') }">
    张
  </a-avatar>
</template>
```

### 2. 如何处理图片加载失败？

```vue
<script setup lang="ts">
const imageUrl = $ref('https://example.com/avatar.jpg')
const loadError = $ref(false)

function handleImageError() {
  loadError = true
}
</script>

<template>
  <a-avatar v-if="loadError" :style="{ backgroundColor: '#3370ff' }">
    张
  </a-avatar>
  <a-avatar v-else :image-url="imageUrl">
    <img :src="imageUrl" @error="handleImageError" />
  </a-avatar>
</template>
```

### 3. 如何调整头像字体大小？

```vue
<template>
  <!-- 使用 auto-fix-font-size 自动调整 -->
  <a-avatar :auto-fix-font-size="true" :size="60">
    张三
  </a-avatar>
  
  <!-- 手动调整 -->
  <a-avatar :size="60" :style="{ fontSize: '20px' }">
    张三
  </a-avatar>
</template>
```

### 4. 如何实现头像上传？

```vue
<script setup lang="ts">
const imageUrl = $ref('')

function handleUpload(file: File) {
  const reader = new FileReader()
  reader.onload = (e) => {
    imageUrl = e.target?.result as string
  }
  reader.readAsDataURL(file)
  return false
}
</script>

<template>
  <a-upload :show-file-list="false" :custom-request="handleUpload">
    <template #upload-button>
      <a-avatar :size="80" :image-url="imageUrl">
        <template #trigger-icon>
          <i class="icon-park-outline:camera" />
        </template>
      </a-avatar>
    </template>
  </a-upload>
</template>
```

## 与其他组件的配合

### 配合下拉菜单使用

```vue
<script setup lang="ts">
const user = $ref({
  name: '张三',
  email: 'zhangsan@example.com',
})
</script>

<template>
  <a-dropdown>
    <a-avatar :style="{ backgroundColor: '#3370ff', cursor: 'pointer' }">
      {{ user.name[0] }}
    </a-avatar>
    <template #content>
      <a-doption>
        <a-space>
          <i class="icon-park-outline:user" />
          个人中心
        </a-space>
      </a-doption>
      <a-doption>
        <a-space>
          <i class="icon-park-outline:setting" />
          设置
        </a-space>
      </a-doption>
      <a-divider />
      <a-doption>
        <a-space>
          <i class="icon-park-outline:logout" />
          退出登录
        </a-space>
      </a-doption>
    </template>
  </a-dropdown>
</template>
```

### 配合 Popover 使用

```vue
<script setup lang="ts">
const user = $ref({
  name: '张三',
  email: 'zhangsan@example.com',
  department: '技术部',
})
</script>

<template>
  <a-popover position="bottom">
    <a-avatar :style="{ backgroundColor: '#3370ff', cursor: 'pointer' }">
      {{ user.name[0] }}
    </a-avatar>
    <template #content>
      <div class="text-center p-2">
        <a-avatar :size="48" :style="{ backgroundColor: '#3370ff' }">
          {{ user.name[0] }}
        </a-avatar>
        <div class="mt-2 font-medium">{{ user.name }}</div>
        <div class="text-sm text-gray-500">{{ user.email }}</div>
        <div class="text-sm text-gray-500">{{ user.department }}</div>
      </div>
    </template>
  </a-popover>
</template>
```

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  avatar: '',
})

function getAvatarColor() {
  return '#3370ff'
}
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="头像">
      <a-space>
        <a-avatar :size="80" :style="{ backgroundColor: getAvatarColor() }">
          {{ form.name ? form.name[0] : '?' }}
        </a-avatar>
        <a-upload :show-file-list="false">
          <template #upload-button>
            <a-button>
              <template #icon><i class="icon-park-outline:upload" /></template>
              上传头像
            </a-button>
          </template>
        </a-upload>
      </a-space>
    </a-form-item>
    
    <a-form-item label="姓名">
      <a-input v-model="form.name" placeholder="请输入姓名" />
    </a-form-item>
  </a-form>
</template>
```
