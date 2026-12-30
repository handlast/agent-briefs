# 最新实际玩家源码一键重建（第14步，2026-12-31 00:39 北京）
**这是当前唯一前置联调源码入口。产品 main 没改，已归档的是授权公开的真实源增量而不是一个可直接 checkout 的远端产品 commit。** 因此仅 clone main 或 git cat-file 直接查询候选 tree 可能找不到代码，但不是源码私有或丢失。禁止以其他旧分支替代、禁止把整个 archive 分支当作工作源码。
在已有两个仓库本地 clone 的情况下（路径改成自己的），在任何终端执行：

```sh
bash /path/to/agent-briefs/scripts/rebuild-player-step14.sh /path/to/vector-world /path/to/new-player-step14
git -C /path/to/new-player-step14 write-tree
# 必须输出：ee9bf7321eac1730f894f1dbf511ef675c70a6ff
```

没有 agent-briefs 本地 clone 时，从[固定脚本路径](scripts/rebuild-player-step14.sh)取文件；如已有 agent-briefs clone 先读取最新 main。脚本以真实公开产品 commit c24d267347167d932f0bc8b84139ff7ddfd53852 与公开 archive/verified-tools 的固定 commit 56fb990766bda6a778aeee16ea7061308ba432b6 为输入；若本地缺对象才 fetch；所有14段每一步均检查真实树哈希。最后为 detached worktree，HEAD 保产品基线（修改在暂存区），**git write-tree** 才是实际正确候选源树。独立任务可先建立仅本地基线 commit（脚本输出命令），禁止 push 或创建远端分支。确保新目录不存在，保护旧工作区。
脚本本体 SHA256 **cb076becdf79401aead9418da4b4d2e0bcb84f21c9f6c88b9b19b37c2e0cdeca**。根使用本地已取得的实际公开 Git 对象独立执行两次，均 BASE+14/14 精确；最后与原14步实际玩家树逐字节哈希相同；重复目标目录拒绝且未写旧源码。脚本的网络缺对象 fetch 后备在对端仍待实测，如 fetch 失败报告确切错误，不能跳步骤，不能声称源码重建已过。无新增分支、无产品 main 改动、无新的私有原件发布。

## Helium 消费端联调须解除的伪阻塞
G01–G03、R01/R02/R04、L01/L02 先运行脚本，使用真实 tools/creative_corner/app.mjs、index.html、first_person.mjs、实际材质/几何消费者及 web/tw-buildings/city/shaders.mjs。真实源码存在后，应继续普通代码/真实契约/独立几何及投影测试，而非笼统写「私有消费端 WAIT_INPUT」；如果缺某个实际依赖，列文件/接口/命令/报错并尝试公开归档或实际定义，仍缺才标 WAIT。已在途明确指定原树的任务先按原base做正逆，兼容验收才重建当前第14步，不能直接套错基线。
实机 GPU、真手机触屏、真人鼠标手感和用户审美仍严格 WAIT；无硬件可先进行 Node、真实几何投影、软件 WebGL2（若环境确实支持）及真实交互回归，不把软件或模拟结果称作硬件或真人。Track A/B若没有用户允许公开的参考图，使用公开作者素材做高层原则参考或真实同机位自家A/B，不公开用户私图、不猜视觉通过。N01/V01/V02可独立代码前置和真实软件浏览器，硬件验收由能运行的端补齐。原任务卡及旧正式状态不自动完成。
