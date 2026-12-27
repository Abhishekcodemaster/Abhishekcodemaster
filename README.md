<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="100%" alt="Abhishek. I build Android apps and a game called Fallen Bell."></picture>
</p>

## Apps I've shipped

<p align="center">
  <a href="https://github.com/Abhishekcodemaster/sakuhin-releases/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sakuhin-dark.svg"><img src="assets/sakuhin-light.svg" width="49%" alt="Sakuhin: discover anime and track your watchlist. Get the APK."></picture></a>
  <a href="https://github.com/Abhishekcodemaster/marquee-releases/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/marquee-dark.svg"><img src="assets/marquee-light.svg" width="49%" alt="Marquee: find movies and shows and where to watch. Get the APK."></picture></a>
</p>

## What I'm building now

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/fallen-bell-dark.svg"><img src="assets/fallen-bell-light.svg" width="99%" alt="Fallen Bell: a game I'm creating, still in development."></picture>
</p>

## About me

```cpp
#include <iostream>
#include <string>
#include <vector>

struct Developer {
    std::string name;
    std::vector<std::string> shipped;
    std::string building;
    std::vector<std::string> goals;
    bool openToCollaborate;
};

int main() {
    const Developer abhishek{
        "Abhishek",
        {"Sakuhin", "Marquee"},
        "Fallen Bell",
        {"Release Fallen Bell",
         "Build cool projects",
         "Contribute to open source"},
        true
    };

    std::cout << abhishek.name << " is working on:\n";
    for (const auto& goal : abhishek.goals) {
        std::cout << "  - " << goal << '\n';
    }
}
```

## What I work with

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"><img src="assets/stack-light.svg" width="100%" alt="Languages: C++, C, Python, JavaScript, HTML, CSS. Tools: Git, GitHub, VS Code, Linux."></picture>
</p>

## Let's build something

I'm up for collaborating on projects and open source, especially anything in C++.

Tried one of my apps? Tell me what broke or what you'd like next: [Sakuhin feedback](https://github.com/Abhishekcodemaster/sakuhin-releases/issues/new) · [Marquee feedback](https://github.com/Abhishekcodemaster/marquee-releases/issues/new)

<!--
  Jab real links mil jayein, unhe yaha add kar dena (ye comment profile pe nahi dikhega):

  [Email](mailto:YOUR-EMAIL-HERE) · [LinkedIn](https://linkedin.com/in/YOUR-USERNAME-HERE)
-->
