# VW-571｜复用真实城市预览的独立浏览器入口

状态：READY（所有者指派），P1。

## 范围
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。已有真实城市入口 `web/tw-buildings/city/index.html` importmap 指向 /vendor/three/build/three.module.min.js，并有实际 core module。前两批20份已静审，使用模拟Three而非真正库。青檐三层独立候选未入main，拿不到时不能冒用；本次优先当前真实城市预览。仅虚构游戏展示与非物理建造，原始生成数据只读，禁止改生产核心、实战、碰撞、真实世界结构或武器。

## 实际任务
从 web/tw-buildings/city/index.html 的本地vendor importmap、createCity/app现有入口提取最小独立准备页；可用仓内vendor，无需npm安装或外部CDN。真实生成建筑和渲染器加载成功后才能启用页面操作，资产未加载显式错误，禁止假3D图。先交合法可运行页面、启动命令和实际依赖图。

## 验收
若本机浏览器可用，实拍真实城市场景；否则实际HTTP返回地址与资源核对，浏览器执行标WAIT。窗口尺寸变化、取消、资源缺失清晰提示。

## 交付
新增独立目录与必要文档/代码（可逆、无生产改动）；真实输入/运行命令、实际输出SHA/字节、独立patch与候选tree。明确能真实运行的部分与WAIT_INPUT。禁止代传凭据、自动邮件、push、远端分支/PR、自派代理、模拟器冒充真实结果；只由所有者人工确认回执。
