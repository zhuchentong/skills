#!/usr/bin/env node

import { promises as fs } from 'fs';
import path from 'path';
import { execSync } from 'child_process';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

/**
 * 检查是否在合并状态
 * @returns {boolean}
 */
function isMergeInProgress() {
  try {
    execSync('git ls-files -u package.json', { encoding: 'utf-8' });
    return true;
  } catch {
    return false;
  }
}

/**
 * 从 Git 读取指定版本的 package.json
 * @param {string} stage - Git stage (2=ours, 3=theirs)
 * @returns {object|null}
 */
function readPackageJsonFromGit(stage) {
  try {
    const content = execSync(`git show :${stage}:package.json`, { 
      encoding: 'utf-8',
      stdio: ['pipe', 'pipe', 'pipe']
    });
    return JSON.parse(content);
  } catch (error) {
    return null;
  }
}

/**
 * 合并依赖项（包含所有依赖，相同依赖优先使用 upstream 版本）
 * @param {object} ours - 当前分支的依赖
 * @param {object} theirs - upstream 的依赖
 * @returns {object}
 */
function mergeDependencies(ours = {}, theirs = {}) {
  const merged = { ...ours };
  
  for (const [key, value] of Object.entries(theirs)) {
    merged[key] = value;
  }
  
  return merged;
}

/**
 * 计算依赖项差异
 * @param {object} ours - 当前分支的依赖
 * @param {object} theirs - upstream 的依赖
 * @returns {object}
 */
function calculateDependencyDiff(ours = {}, theirs = {}) {
  const diff = {
    added: [],
    removed: [],
    changed: []
  };
  
  const allKeys = new Set([...Object.keys(ours), ...Object.keys(theirs)]);
  
  for (const key of allKeys) {
    if (!(key in ours)) {
      diff.added.push({ name: key, version: theirs[key] });
    } else if (!(key in theirs)) {
      diff.removed.push({ name: key, version: ours[key] });
    } else if (ours[key] !== theirs[key]) {
      diff.changed.push({ 
        name: key, 
        ours: ours[key], 
        theirs: theirs[key] 
      });
    }
  }
  
  return diff;
}

/**
 * 格式化依赖项差异显示
 * @param {object} diff - 依赖项差异
 * @param {string} fieldName - 字段名称
 */
function displayDependencyDiff(diff, fieldName) {
  if (diff.added.length === 0 && diff.removed.length === 0 && diff.changed.length === 0) {
    return;
  }
  
  console.log(`  ${fieldName}:`);
  
  if (diff.added.length > 0) {
    console.log(`    + 添加 ${diff.added.length} 个依赖 (from upstream)`);
    diff.added.forEach(item => {
      console.log(`      + ${item.name}: ${item.version}`);
    });
  }
  
  if (diff.removed.length > 0) {
    console.log(`    - 保留 ${diff.removed.length} 个独有依赖 (from ours)`);
    diff.removed.forEach(item => {
      console.log(`      - ${item.name}: ${item.version}`);
    });
  }
  
  if (diff.changed.length > 0) {
    console.log(`    ↻ 更新 ${diff.changed.length} 个依赖 (to upstream)`);
    diff.changed.forEach(item => {
      console.log(`      ↻ ${item.name}: ${item.ours} → ${item.theirs}`);
    });
  }
}

/**
 * 主函数
 */
async function main() {
  try {
    const packageJsonPath = path.join(process.cwd(), 'package.json');
    
    console.log('正在检测合并状态...\n');
    
    if (!isMergeInProgress()) {
      console.log('✗ 未检测到 package.json 合并冲突');
      console.log('提示: 请确保当前在合并状态且 package.json 有冲突');
      process.exit(1);
    }
    
    console.log('正在读取 package.json...\n');
    
    const ours = readPackageJsonFromGit(2);
    const theirs = readPackageJsonFromGit(3);
    
    if (!ours || !theirs) {
      console.log('✗ 无法从 Git 读取 package.json');
      console.log('提示: 请确保 Git 状态正常');
      process.exit(1);
    }
    
    console.log('合并策略:');
    console.log('  - name: 保留当前项目');
    console.log('  - version: 保留当前项目');
    console.log('  - dependencies/devDependencies/peerDependencies: 合并（优先 upstream）');
    console.log('  - 其他字段: 使用 upstream\n');
    
    const depsDiff = calculateDependencyDiff(ours.dependencies, theirs.dependencies);
    const devDepsDiff = calculateDependencyDiff(ours.devDependencies, theirs.devDependencies);
    const peerDepsDiff = calculateDependencyDiff(ours.peerDependencies, theirs.peerDependencies);
    
    if (depsDiff.added.length > 0 || depsDiff.removed.length > 0 || depsDiff.changed.length > 0 ||
        devDepsDiff.added.length > 0 || devDepsDiff.removed.length > 0 || devDepsDiff.changed.length > 0 ||
        peerDepsDiff.added.length > 0 || peerDepsDiff.removed.length > 0 || peerDepsDiff.changed.length > 0) {
      console.log('依赖项变更详情:\n');
      displayDependencyDiff(depsDiff, 'dependencies');
      displayDependencyDiff(devDepsDiff, 'devDependencies');
      displayDependencyDiff(peerDepsDiff, 'peerDependencies');
      console.log('');
    }
    
    const mergedDependencies = mergeDependencies(ours.dependencies, theirs.dependencies);
    const mergedDevDependencies = mergeDependencies(ours.devDependencies, theirs.devDependencies);
    const mergedPeerDependencies = mergeDependencies(ours.peerDependencies, theirs.peerDependencies);
    
    const merged = {
      ...theirs,
      
      name: ours.name,
      version: ours.version,
      
      dependencies: mergedDependencies,
      devDependencies: mergedDevDependencies,
      peerDependencies: mergedPeerDependencies
    };
    
    const ordered = {};
    ordered.name = merged.name;
    ordered.version = merged.version;
    
    if (merged.description) ordered.description = merged.description;
    if (merged.keywords) ordered.keywords = merged.keywords;
    if (merged.license) ordered.license = merged.license;
    if (merged.author) ordered.author = merged.author;
    if (merged.repository) ordered.repository = merged.repository;
    if (merged.homepage) ordered.homepage = merged.homepage;
    if (merged.bugs) ordered.bugs = merged.bugs;
    
    if (merged.scripts) ordered.scripts = merged.scripts;
    
    if (merged.dependencies && Object.keys(merged.dependencies).length > 0) {
      ordered.dependencies = merged.dependencies;
    }
    if (merged.devDependencies && Object.keys(merged.devDependencies).length > 0) {
      ordered.devDependencies = merged.devDependencies;
    }
    if (merged.peerDependencies && Object.keys(merged.peerDependencies).length > 0) {
      ordered.peerDependencies = merged.peerDependencies;
    }
    if (merged.optionalDependencies && Object.keys(merged.optionalDependencies).length > 0) {
      ordered.optionalDependencies = merged.optionalDependencies;
    }
    if (merged.bundledDependencies) {
      ordered.bundledDependencies = merged.bundledDependencies;
    }
    
    for (const [key, value] of Object.entries(merged)) {
      if (!(key in ordered)) {
        ordered[key] = value;
      }
    }
    
    await fs.writeFile(packageJsonPath, JSON.stringify(ordered, null, 2) + '\n', 'utf-8');
    
    console.log('✓ package.json 已合并完成\n');
    console.log('合并摘要:');
    console.log(`  - name: ${ours.name} (保留当前项目)`);
    console.log(`  - version: ${ours.version} (保留当前项目)`);
    
    const depsCount = Object.keys(ordered.dependencies || {}).length;
    const devDepsCount = Object.keys(ordered.devDependencies || {}).length;
    const peerDepsCount = Object.keys(ordered.peerDependencies || {}).length;
    
    console.log(`  - dependencies: ${depsCount} 个`);
    console.log(`  - devDependencies: ${devDepsCount} 个`);
    console.log(`  - peerDependencies: ${peerDepsCount} 个`);
    console.log('  - 其他字段: 使用 upstream\n');
    
    console.log('下一步: git add package.json');
    
  } catch (error) {
    console.error('\n✗ 错误:', error.message);
    console.error('\n建议操作:');
    console.error('1. 检查 Git 状态: git status');
    console.error('2. 手动编辑 package.json');
    console.error('3. 删除冲突标记 (<<<<<<<, =======, >>>>>>>)');
    console.error('4. 保存文件');
    console.error('5. 运行: git add package.json');
    process.exit(1);
  }
}

main();
