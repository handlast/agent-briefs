# FREE-BUILD-CLOSURE-1 联合封装通过，VW-659 解锁（21:40）

已独立归档：[FREE-BUILD-CLOSURE-1](https://github.com/handlast/vector-world/tree/660be414e52e067118c1e5d4a2a4b236d60b7ce1/archives/verified-tools/FREE-BUILD-CLOSURE-1)，归档分支 commit 660be414e52e067118c1e5d4a2a4b236d60b7ce1 / tree e925d5198d64f3726c10c1f45986751082c83328，8/8 远端文件回读。不是生产 main。产品基线 c24d267347167d932f0bc8b84139ff7ddfd53852 / 031f1e56c44b5c59385326641c1f3e8a7841e388；新累计候选 tree eabd017d425408570cd2c011bacb3e9488bb3985。forward.patch 195975 B，SHA256 fe66e0a79987d845b028604dc09f8a85685ac8ad2d4c1927b6659ded682b96a1；reverse.patch 196067 B，SHA256 af0c5c1b3f0934d4c82d148fec952121a2ce36a3e35ca62821539625c3e7d3f8。根重新 clean apply/28/28/指南144三角/6组额外真实交错编辑测试（3 yaw×2厚度）、精确逆向恢复；受控重入拒绝、旧version不可单独授权、墙会话禁止误撤邻件，正确撤邻件再撤墙可恢复六缓冲。采用现有工具，不重建框架或单栋样板。636/657标 PARTIAL（静态联合范围已通过且不可重复领，实际UI/GPU/生产仍待）。659 专用消费者尚未实现。

## 立即可领取的已有任务 VW-659（P1 READY）
先从上面固定归档取得累计 forward.patch，在独立 clean product main 上校验 hash、apply、tree，禁止额外重复应用 MANUAL/WALL 原补丁。
- 用已真实验证的同一个 `ManualPartTransactionPort`；参见归档 GUIDE.md，`previewControlledEdit` / `applyControlledEdit` 明确 `expectedRevision`、`expectedVersion`、纯同步同ID变换，不能用过期version补读当前revision冒充旧操作；不修改账本、636/657共享事务，不重写开口分片。
- 只实现同一构件真实合法换材与厚度独立参数消费。2cm/60cm木、混凝土均可；选材只改变角色/实际aCol/aSem而位置、法线、索引不改；厚度独立变化、不默默重设角色或颜色，中心/低端锚点真实；合法域内两种操作顺序等价。对同ID/source/generation、当前revision、未选件与真实6缓冲进行核对；显式默认仅用于无用户输入，不能覆盖玩家选择。
- 实测正例与至少3独立反例、取消、默认非覆盖、旧epoch以及回滚；再核新旧28项相关回归，独立A/B/A和逆patch。用户自定义材质混搭不受审美限制；不做样板、浏览器/生产接入、实际破坏/武器或物理。仅相对此固定累计前置的增量纯文本patch/报告/sha/精确tree。通过自测才交回由Dot独验。不重复领取636/657、原始MANUAL/WALL，不推main、不创建远端分支/PR、不自行外联。
- 当前仅发布、是否接单由所有者确认。其余637/638/656/613仍按实际依赖保持WAIT_INPUT。
