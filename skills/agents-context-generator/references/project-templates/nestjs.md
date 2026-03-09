# NestJS 项目模板

本文档提供 NestJS 项目的文档生成指南。NestJS 是一个用于构建高效、可扩展的 Node.js 服务器端应用程序的框架。

## 项目特征识别

### 关键文件

| 文件 | 说明 | 检测内容 |
|------|------|----------|
| `nest-cli.json` | Nest CLI 配置 | NestJS 项目配置 |
| `package.json` | 项目配置 | `@nestjs/core` 依赖 |
| `tsconfig.json` | TypeScript 配置 | TypeScript 配置 |
| `src/` | 源码目录 | NestJS 模块结构 |
| `src/main.ts` | 入口文件 | 应用启动文件 |
| `src/app.module.ts` | 根模块 | 应用根模块 |
| `nest-cli.json` | CLI 配置 | Nest CLI 配置 |

### NestJS 检测

**NestJS 项目特征**:
- `@nestjs/core` 依赖
- `nest-cli.json` 配置文件
- `src/main.ts` 入口文件
- `src/app.module.ts` 根模块
- `*.module.ts` 模块文件
- `*.controller.ts` 控制器文件
- `*.service.ts` 服务文件

## AGENTS.md 模板

### 文件加载规则

```markdown
## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

以下文件**仅在相关任务时**加载：

**创建模块**：
@.agents-context/04-development-patterns/12.dev-module-patterns.md

**创建控制器**：
@.agents-context/04-development-patterns/13.dev-controller-patterns.md

**创建服务**：
@.agents-context/04-development-patterns/14.dev-service-patterns.md

**创建中间件**：
@.agents-context/04-development-patterns/15.dev-middleware-patterns.md

**数据库集成**：
@.agents-context/04-development-patterns/16.dev-database-patterns.md

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md
```

### 核心约束

```markdown
## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: 必须使用 {包管理器} {版本要求}
- **Node 版本**: 需要 Node.js {版本要求}
- **NestJS 版本**: {NestJS 版本}
- **TypeScript**: 必须使用 TypeScript
- **提交前检查**: 必须运行 `{命令}`
- **测试框架**: Jest (NestJS 默认)
- **数据库**: {数据库类型}
```

### 核心编码实践

```markdown
## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **模块命名**: 使用 `*.module.ts` 后缀（如 `user.module.ts`）
- **控制器命名**: 使用 `*.controller.ts` 后缀（如 `user.controller.ts`）
- **服务命名**: 使用 `*.service.ts` 后缀（如 `user.service.ts`）
- **DTO 命名**: 使用 `*.dto.ts` 后缀（如 `create-user.dto.ts`）
- **接口命名**: 使用 `*.interface.ts` 后缀（如 `user.interface.ts`）
- **文件命名**: 使用 kebab-case（如 `user-list.service.ts`）
- **类命名**: 使用 PascalCase（如 `UserService`）
- **方法命名**: 使用 camelCase（如 `findAll()`）
- **注释规范**: 必须使用中文
- **装饰器顺序**: Module -> Controller -> Provider -> UseGuards -> Interceptors
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行
```

## .agents-context 结构

### 01-project-overview/

#### 01.ref-architecture.md

```markdown
# 架构设计

## 技术栈

- **框架**: NestJS {版本}
- **语言**: TypeScript
- **运行时**: Node.js
- **包管理器**: {包管理器}

## 架构模式

NestJS 采用以下架构模式：

- **模块化 (Modular)**: 应用程序组织为多个模块
- **依赖注入 (Dependency Injection)**: 通过 IoC 容器管理依赖
- **控制器 (Controllers)**: 处理 HTTP 请求
- **提供者 (Providers)**: 包含业务逻辑的服务
- **中间件 (Middleware)**: 请求处理管道中的函数
- **管道 (Pipes)**: 数据转换和验证
- **守卫 (Guards)**: 权限和认证
- **拦截器 (Interceptors)**: AOP 编程

## 架构层次

\`\`\`
┌─────────────────────────────────────┐
│      Controllers (控制器层)           │
├─────────────────────────────────────┤
│        Services (服务层)              │
├─────────────────────────────────────┤
│   Repositories (数据访问层)          │
├─────────────────────────────────────┤
│      Database (数据库层)              │
└─────────────────────────────────────┘
\`\`\`

## 目录结构

\`\`\`
nestjs-project/
├── src/
│   ├── main.ts              # 应用入口
│   ├── app.module.ts        # 根模块
│   ├── modules/             # 功能模块
│   │   ├── user/
│   │   │   ├── user.module.ts
│   │   │   ├── user.controller.ts
│   │   │   ├── user.service.ts
│   │   │   ├── user.entity.ts
│   │   │   ├── user.dto.ts
│   │   │   └── user.interface.ts
│   ├── common/              # 公共模块
│   │   ├── decorators/      # 自定义装饰器
│   │   ├── filters/         # 异常过滤器
│   │   ├── guards/          # 守卫
│   │   ├── interceptors/    # 拦截器
│   │   ├── pipes/           # 管道
│   │   └── middleware/      # 中间件
│   ├── config/              # 配置
│   └── database/            # 数据库配置
├── test/                    # 测试文件
├── nest-cli.json            # Nest CLI 配置
├── tsconfig.json            # TypeScript 配置
└── package.json             # 项目配置
\`\`\`

## 模块系统

NestJS 使用模块化架构：

- **根模块 (AppModule)**: 应用程序的根模块
- **功能模块**: 按功能划分的模块（如 UserModule）
- **共享模块**: 可重用的模块（如 CommonModule）
- **核心模块**: 核心功能模块（如 DatabaseModule）
```

#### 02.ref-environment.md

```markdown
# 环境要求

## 必需软件

- **Node.js**: {版本要求}
- **包管理器**: {包管理器} {版本要求}
- **TypeScript**: 必需
- **数据库**: {数据库类型}

## 安装依赖

\`\`\`bash
{包管理器} install
\`\`\`

## 启动开发

\`\`\`bash
{包管理器} run start:dev
\`\`\`

## 环境配置

NestJS 使用 `.env` 文件管理环境变量：

\`\`\`bash
# .env
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_USER=postgres
DATABASE_PASSWORD=password
DATABASE_NAME=nest_db
\`\`\`

使用环境变量：

\`\`\`typescript
// app.module.ts
import { ConfigModule } from '@nestjs/config';

@Module({
  imports: [
    ConfigModule.forRoot({
      isGlobal: true,
    }),
  ],
})
export class AppModule {}
\`\`\`
```

### 02-commands-reference/

#### 01.cmd-dev.md

```markdown
# 开发命令

## 启动开发服务器

\`\`\`bash
# 开发模式（热重载）
{包管理器} run start:dev

# 调试模式
{包管理器} run start:debug

# 生产模式
{包管理器} run start:prod
\`\`\`

## Nest CLI 命令

\`\`\`bash
# 创建模块
nest g module user

# 创建控制器
nest g controller user

# 创建服务
nest g service user

# 创建完整模块（包含 module, controller, service, dto）
nest g resource user
\`\`\`

## 开发工具

- **热重载**: 代码修改后自动重启
- **调试**: 支持 Node.js 调试器
- **Swagger**: API 文档自动生成
```

#### 02.cmd-build.md

```markdown
# 构建命令

## 构建

\`\`\`bash
# 构建
{包管理器} run build

# 构建并监控文件变化
{包管理器} run build:watch
\`\`\`

## 构建产物

- 输出目录: `dist/`
- 入口文件: `dist/main.js`
```

#### 03.cmd-lint.md

```markdown
# 代码质量

## 类型检查

\`\`\`bash
{包管理器} run type-check
\`\`\`

## 代码检查

\`\`\`bash
{包管理器} run lint

# 自动修复
{包管理器} run lint:fix
\`\`\`

## 测试

\`\`\`bash
# 单元测试
{包管理器} run test

# e2e 测试
{包管理器} run test:e2e

# 测试覆盖率
{包管理器} run test:cov
\`\`\`
```

### 03-coding-standards/

#### 03.std-typescript.md (增强版)

```markdown
# TypeScript 使用规范

## 装饰器使用

NestJS 大量使用装饰器：

\`\`\`typescript
// ✅ 正确
@Controller('users')
export class UserController {
  @Get()
  findAll() {
    return [];
  }
}

// 装饰器顺序
@Module({})
@Controller('users')
@UseGuards(AuthGuard)
export class UserController {}
\`\`\`

## 依赖注入

\`\`\`typescript
// ✅ 推荐 - 构造函数注入
constructor(private readonly userService: UserService) {}

// ❌ 避免 - 属性注入
@Inject()
private readonly userService: UserService;
\`\`\`

## 接口定义

\`\`\`typescript
// DTO 接口
export interface CreateUserDto {
  name: string;
  email: string;
  age?: number;
}

// 实体接口
export interface User {
  id: number;
  name: string;
  email: string;
  createdAt: Date;
}
\`\`\`

## 泛型使用

\`\`\`typescript
// 分页响应
export interface PaginationResponse<T> {
  data: T[];
  total: number;
  page: number;
  limit: number;
}

// 使用
async findAll(): Promise<PaginationResponse<User>> {
  // ...
}
\`\`\`
```

### 04-development-patterns/

#### 12.dev-module-patterns.md

```markdown
# 模块开发模式

## 创建模块

\`\`\`typescript
// user/user.module.ts
import { Module } from '@nestjs/common';
import { UserController } from './user.controller';
import { UserService } from './user.service';

@Module({
  controllers: [UserController],
  providers: [UserService],
  exports: [UserService], // 导出供其他模块使用
})
export class UserModule {}
\`\`\`

## 模块导入

\`\`\`typescript
// app.module.ts
import { Module } from '@nestjs/common';
import { UserModule } from './user/user.module';

@Module({
  imports: [UserModule],
})
export class AppModule {}
\`\`\`

## 共享模块

\`\`\`typescript
// common/common.module.ts
import { Module, Global } from '@nestjs/common';
import { LoggerService } from './logger.service';

@Global() // 全局模块
@Module({
  providers: [LoggerService],
  exports: [LoggerService],
})
export class CommonModule {}
\`\`\`

## 动态模块

\`\`\`typescript
// database/database.module.ts
import { Module, DynamicModule } from '@nestjs/common';

@Module({})
export class DatabaseModule {
  static forRoot(options: DatabaseOptions): DynamicModule {
    return {
      module: DatabaseModule,
      providers: [
        {
          provide: 'DATABASE_OPTIONS',
          useValue: options,
        },
      ],
    };
  }
}

// 使用
@Module({
  imports: [DatabaseModule.forRoot({ host: 'localhost' })],
})
export class AppModule {}
\`\`\`

## 最佳实践

- 单一职责：每个模块只负责一个功能
- 循环依赖：避免模块间的循环依赖
- 导出服务：需要共享的服务要导出
- 全局模块：谨慎使用全局模块
```

#### 13.dev-controller-patterns.md

```markdown
# 控制器开发模式

## 基本控制器

\`\`\`typescript
// user.controller.ts
import { Controller, Get, Post, Body, Param } from '@nestjs/common';
import { UserService } from './user.service';
import { CreateUserDto } from './create-user.dto';

@Controller('users')
export class UserController {
  constructor(private readonly userService: UserService) {}

  @Get()
  findAll() {
    return this.userService.findAll();
  }

  @Get(':id')
  findOne(@Param('id') id: string) {
    return this.userService.findOne(+id);
  }

  @Post()
  create(@Body() createUserDto: CreateUserDto) {
    return this.userService.create(createUserDto);
  }
}
\`\`\`

## 请求装饰器

\`\`\`typescript
@Controller('users')
export class UserController {
  @Get()
  findAll(@Query() query: any) {} // 查询参数

  @Post()
  create(@Body() body: CreateUserDto) {} // 请求体

  @Get(':id')
  findOne(@Param('id') id: string) {} // 路由参数

  @Put(':id')
  update(
    @Param('id') id: string,
    @Body() body: UpdateUserDto
  ) {} // 组合使用

  @Get('profile')
  getProfile(@Headers('authorization') token: string) {} // 请求头
}
\`\`\`

## 响应格式

\`\`\`typescript
@Controller('users')
export class UserController {
  @Get()
  @HttpCode(200) // 自定义状态码
  findAll() {
    return {
      code: 200,
      message: 'Success',
      data: [],
    };
  }

  @Post()
  @HttpCode(201) // 创建资源返回 201
  create(@Body() body: CreateUserDto) {
    return this.userService.create(body);
  }
}
\`\`\`

## 最佳实践

- 瘦控制器：控制器只负责接收请求和返回响应
- 路由前缀：使用 `@Controller()` 装饰器设置路由前缀
- DTO 验证：使用 class-validator 验证请求数据
- 异常处理：抛出 HttpException 而非直接返回错误
```

#### 14.dev-service-patterns.md

```markdown
# 服务开发模式

## 基本服务

\`\`\`typescript
// user.service.ts
import { Injectable } from '@nestjs/common';
import { User } from './user.entity';
import { CreateUserDto } from './create-user.dto';

@Injectable()
export class UserService {
  private users: User[] = [];

  findAll(): User[] {
    return this.users;
  }

  findOne(id: number): User {
    const user = this.users.find(u => u.id === id);
    if (!user) {
      throw new NotFoundException('User not found');
    }
    return user;
  }

  create(createUserDto: CreateUserDto): User {
    const user = {
      id: Date.now(),
      ...createUserDto,
    };
    this.users.push(user);
    return user;
  }
}
\`\`\`

## 数据库集成

\`\`\`typescript
// user.service.ts
import { Injectable } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { User } from './user.entity';

@Injectable()
export class UserService {
  constructor(
    @InjectRepository(User)
    private readonly userRepository: Repository<User>,
  ) {}

  async findAll(): Promise<User[]> {
    return this.userRepository.find();
  }

  async findOne(id: number): Promise<User> {
    const user = await this.userRepository.findOne({ where: { id } });
    if (!user) {
      throw new NotFoundException('User not found');
    }
    return user;
  }

  async create(createUserDto: CreateUserDto): Promise<User> {
    const user = this.userRepository.create(createUserDto);
    return this.userRepository.save(user);
  }
}
\`\`\`

## 最佳实践

- 业务逻辑：服务包含业务逻辑
- 异常处理：抛出适当的异常
- 异步操作：使用 async/await
- 依赖注入：通过构造函数注入依赖
```

#### 15.dev-middleware-patterns.md

```markdown
# 中间件开发模式

## 创建中间件

\`\`\`typescript
// logger.middleware.ts
import { Injectable, NestMiddleware } from '@nestjs/common';
import { Request, Response, NextFunction } from 'express';

@Injectable()
export class LoggerMiddleware implements NestMiddleware {
  use(req: Request, res: Response, next: NextFunction) {
    console.log(`[${new Date().toISOString()}] ${req.method} ${req.url}`);
    next();
  }
}
\`\`\`

## 应用中间件

\`\`\`typescript
// app.module.ts
import { Module, NestModule, MiddlewareConsumer } from '@nestjs/common';
import { LoggerMiddleware } from './common/middleware/logger.middleware';
import { UserController } from './user/user.controller';

@Module({
  imports: [UserModule],
})
export class AppModule implements NestModule {
  configure(consumer: MiddlewareConsumer) {
    consumer
      .apply(LoggerMiddleware)
      .forRoutes(UserController); // 应用到特定控制器

    // 或者应用到所有路由
    // .forRoutes('*');
  }
}
\`\`\`

## 函数式中间件

\`\`\`typescript
// logger.middleware.ts
export function logger(req: Request, res: Response, next: NextFunction) {
  console.log(`Request...`);
  next();
}

// 使用
consumer.apply(logger).forRoutes('*');
\`\`\`

## 全局中间件

\`\`\`typescript
// main.ts
import { NestFactory } from '@nestjs/core';
import { AppModule } from './app.module';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);
  
  // 全局中间件
  app.use((req, res, next) => {
    console.log('Global middleware');
    next();
  });
  
  await app.listen(3000);
}
bootstrap();
\`\`\`

## 最佳实践

- 单一职责：中间件只负责一个功能
- 日志记录：记录请求和响应
- 权限验证：验证用户权限
- 性能监控：监控请求处理时间
```

#### 16.dev-database-patterns.md

```markdown
# 数据库集成模式

## TypeORM 集成

### 安装

\`\`\`bash
{包管理器} add @nestjs/typeorm typeorm pg
{包管理器} add -D @types/pg
\`\`\`

### 配置

\`\`\`typescript
// app.module.ts
import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';

@Module({
  imports: [
    TypeOrmModule.forRoot({
      type: 'postgres',
      host: 'localhost',
      port: 5432,
      username: 'postgres',
      password: 'password',
      database: 'nest_db',
      entities: [],
      synchronize: true,
    }),
  ],
})
export class AppModule {}
\`\`\`

## 实体定义

\`\`\`typescript
// user.entity.ts
import { Entity, Column, PrimaryGeneratedColumn } from 'typeorm';

@Entity()
export class User {
  @PrimaryGeneratedColumn()
  id: number;

  @Column()
  name: string;

  @Column({ unique: true })
  email: string;

  @Column({ default: true })
  isActive: boolean;

  @Column({ type: 'timestamp', default: () => 'CURRENT_TIMESTAMP' })
  createdAt: Date;
}
\`\`\`

## Repository 模式

\`\`\`typescript
// user.module.ts
import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';
import { UserService } from './user.service';
import { UserController } from './user.controller';
import { User } from './user.entity';

@Module({
  imports: [TypeOrmModule.forFeature([User])],
  controllers: [UserController],
  providers: [UserService],
})
export class UserModule {}
\`\`\`

## 最佳实践

- 连接池：配置数据库连接池
- 迁移：使用数据库迁移管理结构变更
- 事务：使用事务保证数据一致性
- 索引：合理使用数据库索引
```

### 07-reference/

#### 03.ref-project-structure.md (NestJS 版本)

```markdown
# 项目结构

## 标准目录结构

\`\`\`
nest-project/
├── src/
│   ├── main.ts                    # 应用入口
│   ├── app.module.ts              # 根模块
│   ├── modules/                   # 功能模块
│   │   ├── user/
│   │   │   ├── user.module.ts
│   │   │   ├── user.controller.ts
│   │   │   ├── user.service.ts
│   │   │   ├── user.entity.ts     # TypeORM 实体
│   │   │   ├── user.dto.ts        # DTO
│   │   │   └── user.interface.ts  # 接口
│   ├── common/                    # 公共模块
│   │   ├── decorators/            # 自定义装饰器
│   │   ├── filters/               # 异常过滤器
│   │   ├── guards/                # 守卫
│   │   ├── interceptors/          # 拦截器
│   │   ├── pipes/                 # 管道
│   │   └── middleware/            # 中间件
│   ├── config/                    # 配置
│   │   ├── database.config.ts
│   │   └── app.config.ts
│   └── database/                  # 数据库配置
│       ├── migrations/            # 数据库迁移
│       └── seeds/                 # 数据库种子
├── test/                          # 测试文件
│   ├── app.e2e-spec.ts
│   └── jest-e2e.json
├── .env                           # 环境变量
├── .env.example                   # 环境变量示例
├── nest-cli.json                  # Nest CLI 配置
├── tsconfig.json                  # TypeScript 配置
├── package.json                   # 项目配置
└── README.md                      # 项目说明
\`\`\`

## 文件说明

- **modules/**: 按功能划分的模块
- **common/**: 公共功能（装饰器、过滤器、守卫等）
- **config/**: 配置文件
- **database/**: 数据库相关（迁移、种子）
- **test/**: 测试文件

## 命名约定

- **模块**: `*.module.ts`
- **控制器**: `*.controller.ts`
- **服务**: `*.service.ts`
- **实体**: `*.entity.ts`
- **DTO**: `*.dto.ts`
- **接口**: `*.interface.ts`
```

## 特殊功能

### 认证授权

```markdown
# 认证授权

## JWT 认证

\`\`\`bash
{包管理器} add @nestjs/jwt @nestjs/passport passport passport-jwt
{包管理器} add -D @types/passport-jwt
\`\`\`

## 配置 JWT

\`\`\`typescript
// auth/auth.module.ts
import { Module } from '@nestjs/common';
import { JwtModule } from '@nestjs/jwt';

@Module({
  imports: [
    JwtModule.register({
      secret: 'secret-key',
      signOptions: { expiresIn: '7d' },
    }),
  ],
})
export class AuthModule {}
\`\`\`

## 使用守卫

\`\`\`typescript
// auth/jwt-auth.guard.ts
import { Injectable } from '@nestjs/common';
import { AuthGuard } from '@nestjs/passport';

@Injectable()
export class JwtAuthGuard extends AuthGuard('jwt') {}
\`\`\`
```

## 生成检查清单

生成 NestJS 项目文档后，确保：

- [ ] 识别 NestJS 版本
- [ ] 识别数据库类型（TypeORM、Prisma、Mongoose 等）
- [ ] 包含 NestJS 特定的文档（模块、控制器、服务等）
- [ ] 包含 TypeScript 使用规范
- [ ] 包含数据库集成说明
- [ ] 所有路径正确
- [ ] 所有命令可以执行
