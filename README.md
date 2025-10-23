# K-Royal

> **[Visit our Website!](https://keelbismark.github.io/K-Royal/)**

**K-Royal** is a cutting-edge language LLM Kelly, developed under the leadership of Keel Bismark from Bismark Studios. This open-source automation tool allows you to automate your Clash Royale gameplay on Windows using an emulated Android phone. The bot uses advanced image recognition, mouse control, and Android emulation to perform a comprehensive range of tasks automatically, letting you focus on strategy while it handles the daily grind.

_Join our [Discord server](https://discord.gg/hDA7Gh4A4y) for support, updates, and community discussions!_

## ✨ Features

### 🎮 **Battle Automation**

- **Trophy Road 1v1 Battles** - Automatically fight in trophy road ladder matches
- **Path of Legends 1v1 Battles** - Battle in the competitive Path of Legends mode
- **2v2 Battles** - Team up with clan members for 2v2 matches
- **Random Decks** - Randomize your deck selection before each battle
- **Smart Battle Management** - Skip fights when chests are full, disable win/loss tracking

### 🎁 **Rewards & Collection**

- **Card Mastery Rewards** - Collect mastery rewards earned from battles
- **Card Upgrades** - Upgrade your current deck after each battle

### ⚙️ **Advanced Settings**

- **Emulator Support** - Works with MEmu, BlueStacks 5, and Google Play Games emulators
- **Render Mode Selection** - Choose between OpenGL, DirectX, and Vulkan rendering
- **Real-time Statistics** - Track wins, losses, chests opened, and more
- **Performance Monitoring** - Monitor bot runtime, failures, and account switches

## 🚀 Setup Instructions

**K-Royal** supports three emulators. Choose the one that works best for your system:

### Option 1: MEmu Emulator

1. **Download MEmu 9.2.5.0** - Get it from the [official site](https://www.memuplay.com/) or use this [working installer](https://drive.google.com/file/d/1FDMa5oKIhbM_X2TGHg6qSi3bnIuIXcPf/view?usp=sharing) (version 9.2.5.0 recommended)
2. **Install MEmu** - Run the MEmu installer
3. **Download K-Royal** - Get the latest release from [https://github.com/keelbismark/K-Royal/releases](https://github.com/keelbismark/K-Royal/releases)
4. **Install K-Royal** - Run the installer
5. **Create the VM** - Start the bot once to let it automatically create the "k-royal-96" MEmu emulator
6. **Install Clash Royale** - Install Clash Royale manually on the "k-royal-96" emulator via Google Play Store
7. **Complete setup** - Open Clash Royale manually, complete the tutorial, and optionally sign in to your account
8. **Close MEmu** - Close the MEmu emulator completely
9. **Start automation** - Start the bot, configure your settings, then click "Start" to begin automation

**Troubleshooting MEmu:**
- Switch render mode to Vulkan, DirectX, or OpenGL if experiencing issues
- Delete the VM and let the bot create a new one
- Enable UEFI in BIOS if needed


### Important Notes

- **Language Setting** - Ensure Clash Royale is set to English for optimal bot performance
- **Tutorial Completion** - The tutorial must be completed manually before starting the bot
- **Account Setup** - Sign in with SuperCell ID or create a new account as needed

## 🔧 Emulator Debugging

Having trouble with your emulator? This section provides troubleshooting tips for common issues with all supported emulators.


### MEmu Emulator Debugging

- **Hardware requirements** - MEmu is more hardware intensive, so if you're on a low-end machine try using Google Play Games emulator instead
- **Black screen or boot issues** - If it's showing a black screen or never fully booting, try adjusting render mode via the ClashBot settings, then start the bot to apply those settings
- **BIOS requirements** - MEmu REQUIRES your BIOS to have UEFI and Hyper-V enabled!
  - Enable UEFI: [https://www.youtube.com/watch?v=uAMLGIlFMdI](https://www.youtube.com/watch?v=uAMLGIlFMdI)
  - Enable Hyper-V: [https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v?tabs=powershell&pivots=windows](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v?tabs=powershell&pivots=windows)
- **Version conflicts** - Some old versions of K-Royal create corrupt instances of MEmu. If you're switching between versions and MEmu is breaking, try deleting your existing MEmu VMs, or reinstalling MEmu entirely

## 🎯 Demo

<img src="https://github.com/keelbismark/K-Royal/blob/master/assets/demo-game.gif?raw=true" width="50%" alt="Game Demo"/><img src="https://github.com/keelbismark/K-Royal/blob/master/assets/demo-gui.gif?raw=true" width="50%" alt="GUI Demo"/>

_Left: Bot automation in action | Right: User interface and controls_

## 🤝 Contributing

We welcome contributions from the community! Whether you have ideas for new features, bug reports, or want to help with development, there are many ways to get involved:

- **Report Issues** - Open an issue on [GitHub Issues](https://github.com/keelbismark/K-Royal/issues)
- **Feature Requests** - Suggest new automation features or improvements
- **Code Contributions** - Check out our [Contributing Guide](CONTRIBUTING.md)
- **Community Support** - Help other users on our [Discord server](https://discord.gg/hDA7Gh4A4y)

## ⚠️ Disclaimer

This tool is designed for educational and automation purposes. Please ensure you comply with Clash Royale's Terms of Service and use responsibly. The developers are not responsible for any consequences resulting from the use of this software.

---

**Made with ❤️ by Keel Bismark and the Bismark Studios community**

_Automate your Clash Royale experience and focus on what matters most - strategy and fun!_
