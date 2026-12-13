# 级数练习 iOS 版

把单文件网页「级数练习.html」用 Capacitor 包成 iOS App。仓库里只放网页源码和 Capacitor 配置，`ios/` 工程由 CI 在 macOS 上现场生成。

## 构建

push 到 `main` 分支会自动触发 GitHub Actions，也可以在 Actions 页面手动运行（workflow_dispatch）。构建产物是**未签名**的 IPA。

## 下载与安装

1. 打开 GitHub 仓库的 Actions 页面，进入最近一次运行。
2. 在页面底部 Artifacts 下载 `DegreePractice-ipa`（zip）。
3. 解压得到 `DegreePractice.ipa`。
4. 在电脑上用爱思助手，选择「IPA 签名」，登录你的 Apple ID，对 IPA 签名。
5. 签名完成后安装到 iPhone。

## 签名过期

- 免费 Apple ID 签名 7 天后过期，需要重新签名安装。
- 付费开发者证书签名的 App 有效期 1 年。

## 首次运行

首次安装后打开 App 若提示未受信任：到 iPhone 的 设置 → 通用 → VPN与设备管理，找到对应开发者证书并点「信任」。
