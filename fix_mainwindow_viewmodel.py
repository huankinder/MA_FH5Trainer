import re

with open('MA_FH5Trainer/MA_FH5Trainer/ViewModels/Windows/MainWindowViewModel.cs', 'r', encoding='utf-8') as f:
    content = f.read()

# Add GamepadButtons property
content = content.replace(
"""    public ObservableCollection<GlobalHotkey> Hotkeys { get; } = [];""",
"""    public ObservableCollection<GlobalHotkey> Hotkeys { get; } = [];

    public Array GamepadButtons => Enum.GetValues(typeof(GamepadButton));"""
)

with open('MA_FH5Trainer/MA_FH5Trainer/ViewModels/Windows/MainWindowViewModel.cs', 'w', encoding='utf-8') as f:
    f.write(content)
