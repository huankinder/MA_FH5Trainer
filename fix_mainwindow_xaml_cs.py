import re

with open('MA_FH5Trainer/MA_FH5Trainer/Views/Windows/MainWindow.xaml.cs', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
"""        if (HotkeysManager.CheckExists(HotKeyBox.HotKey.Key, HotKeyBox.HotKey.ModifierKeys))
        {
            MessageBox.Show("Hotkey already exists!", "Warning", MessageBoxButton.OK, MessageBoxImage.Warning);
            return;
        }

        hotkey.Key = HotKeyBox.HotKey.Key;
        hotkey.Modifier = HotKeyBox.HotKey.ModifierKeys;
        hotkey.Hotkey = HotKeyBox.HotKey;""",
"""
        hotkey.Key = HotKeyBox.HotKey.Key;
        hotkey.Modifier = HotKeyBox.HotKey.ModifierKeys;
        hotkey.GamepadButton = GamepadComboBox.SelectedItem is GamepadButton btn ? btn : GamepadButton.None;
        hotkey.Hotkey = HotKeyBox.HotKey;"""
)

with open('MA_FH5Trainer/MA_FH5Trainer/Views/Windows/MainWindow.xaml.cs', 'w', encoding='utf-8') as f:
    f.write(content)
