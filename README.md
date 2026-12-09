# 三个窗 · Three Wins

一个单文件的抖音内容聚合页：**梗 / 情感 / 故事** 三栏，滚筒式上下滚动翻阅。

- 在线版本：https://4mmjhrmx836fk.doubao.link/app/app_17kmvjemc4s
- 纯前端，单 HTML 自包含，无构建依赖即可打开 `index.html`

## 功能

- **三栏滚筒**：滚轮、拖拽、左右箭头切换，索引取模实现首尾相连，没有边界。
- **整卡点击**：点故事卡读全文，全文层可点卡片外任意位置关闭。
- **随机跳转**：点随机按钮时从当前位置真实翻滚（最多 7 张）到目标，越接近越慢，2 秒内停稳；静默自动换则直接瞬切。
- **主题系统**：7 套预设（极简白 / 奶油 / 莫兰迪 / 樱花 / 宣纸 / 暗夜 / 赛博），CSS 变量驱动。
- **自定义背景**：支持图片、GIF、视频，叠加主题水洗与蒙版浓度，浅色主题自动浅底深字、暗色主题深底浅字。
- **背景音乐**：本地上传、音量调节、右上角音符一键静音（含视频声音）。
- **自动播放**：故事停手自动展开全文、梗 / 情感停手自动换下一条，秒数可调。
- 偏好全部存 `localStorage`（键 `sange_theme_v2`）。

## 文件

| 文件 | 说明 |
| --- | --- |
| `index.html` | 构建产物，直接可用的单文件应用 |
| `template2.html` | 主模板，含 `__MEMES__` / `__EMOSRC__` / `__EMO__` / `__STORIES__` 占位符 |
| `build2.py` | 构建脚本：读取 `v1/index.html` 的数据与 `extra_data.json`，注入模板生成 `index.html` |
| `extra_data.json` | 增量内容（新增来源与文案 / 故事） |
| `v1/index.html` | 初版源码，作为数据源保留 |

## 构建

```bash
python build2.py                          # 输出 三格窗-v3.html（本地调试用）
python build2.py --out dist/index.html    # CI 用：直接输出到 dist/
```

## 自动构建

`.github/workflows/build.yml`：push 到 `main`（或手动触发）后

1. 跑 `build2.py --out dist/index.html` 生成单文件应用；
2. 若产物有变化，以 `chore(build)` 提交回 `dist/index.html`；
3. 用 `actions/deploy-pages` 把 `dist/` 发布到 GitHub Pages。

## 桌面版（Windows）

`_exe/app.py` 用 pywebview（Edge WebView2）把单文件页面包成一个原生窗口，偏好存在 `%LOCALAPPDATA%\ThreeWins`。

```bash
pip install pywebview pyinstaller
cd _exe
pyinstaller --noconfirm --onefile --windowed --name "三个窗" --icon icon.ico --add-data "三格窗-v3.html;." app.py
```

产物 `dist/三个窗.exe`（约 12 MB，免安装）；外链用系统默认浏览器打开。

## iOS 版

`ios-src/` 是 Capacitor 7 工程（Bundle ID `com.cimshy.threewins`，最低 iOS 14）。网页产物由 `build2.py` 生成后 `npx cap copy ios` 同步进 `ios/App/App/public`。

`.github/workflows/ios.yml`（`runs-on: macos-15`）会构建**未签名**的 ipa：checkout → 生成网页 → npm install + cap copy → pod install → `xcodebuild CODE_SIGNING_ALLOWED=NO` → 打包 `Payload/App.app` → 上传 artifact。

未签名 ipa 不能直接装，需自行签名（任选其一）：

- **Sideloadly / AltStore / SideStore**：用个人 Apple ID 签名后通过数据线或无线安装，免费账号有效期 7 天；
- **Xcode**：用自己的 Team 打开 `ios-src/ios/App/App.xcworkspace`，选真机直接 Run。

另外，网页本身也做了 iOS 主屏幕适配（`apple-mobile-web-app-capable` + 图标），可以在 Safari 里「添加到主屏幕」得到一个全屏版本，不需要签名。

Pages 源已设为「GitHub Actions」，线上地址：https://cimshy.github.io/Three-Wins/

## 安全与隐私

- **无后端、无埋点**：整个应用只有一个 HTML 文件，没有 `fetch` / `XMLHttpRequest` / WebSocket，不加载任何第三方脚本、字体或统计代码。唯一的出站链接是指向抖音原始视频的「原视频」按钮。
- **CSP 收紧**：页面头部的 `Content-Security-Policy` 限制为 `default-src 'self'`，图片 / 媒体仅允许 `data:` 与 `blob:`（本地背景图、背景音乐需要），`connect-src 'none'` 禁止任何网络请求，`frame-ancestors 'none'` 防止被 iframe 嵌套，并设置 `referrer: no-referrer` 不外泄来源。
- **XSS 防护**：所有入库文案渲染前统一走 `esc()`（转义 `& < > " '`），标题 / 正文用 `textContent` 写入；外链统一经 `safeUrl()` 只放行 `http(s)`，非 http(s) 协议直接隐藏按钮。
- **数据只在本机**：主题、背景图 / 视频、背景音乐、收藏、自动播放设置全部存在浏览器 `localStorage`（键 `sange_theme_v2`），不会上传到任何服务器；上传的音乐以 dataURL 存放，文件较大时可能超出配额而只在本标签页生效。
- **公网发布注意**：仓库与 Pages 均为公开，页面内容整理自公开短视频的口播文案，版权归原作者。若你是原作者不希望被收录，开 issue 告知即可删除对应条目。

## 说明

内容来自公开短视频平台的口播整理，仅作个人浏览归档。