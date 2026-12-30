# Capabilities

Mutable, self-written packages. Core code may not be edited from here.

Each capability needs:

```text
capabilities/<name>/
├── manifest.json   # name, version, permissions, entrypoint, tests
├── <code>
├── tests/
└── README.md
```

Permissions: `browser`, `wallet`, `discord.read`, `discord.send`, `discord.moderate`, `network`, `filesystem`.
