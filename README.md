# ci-enricomi-demo

演示仓库：**public 仓库 + GitHub 官方 `ubuntu-latest` + `EnricoMi/publish-unit-test-result-action@v2`**
在 PR 页面展示单元测试结果。

## 它做了什么

`pytest --junitxml` 产出 JUnit XML → `EnricoMi/publish-unit-test-result-action@v2` 读取后：

- 在 PR 上发/更新一条评论（总数、通过、失败、耗时、失败用例明细、与上次运行的差异）；
- 建一个 check run「单元测试结果」，失败用例以行内注解挂在代码行上；
- 写 job summary。

## 前提

- 仓库是 public → 官方托管 runner 免费，且具备 Docker（v2 是 Docker action）；
- PR 来自**本仓库分支**时 token 可写；来自 fork 时 token 只读，需要在仓库设置里允许
  "Send write tokens to workflows from fork pull requests"，或改用 workflow_run 拆两段。

## 本地运行

```bash
python -m pytest tests -v
```
