import re

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'r', encoding='utf-8') as f:
    content = f.read()

# Make sure we don't have scope issues with the loop variable `hotkey` inside the Task.Run lambda.
content = content.replace(
"""                                    hotkey.IsPressed = true;
                                    Task.Run(async () =>
                                    {
                                        while (hotkey.IsPressed)
                                        {
                                            Application.Current.Dispatcher.Invoke(() => hotkey.Callback());
                                            await Task.Delay(hotkey.Interval);
                                        }
                                    });""",
"""                                    hotkey.IsPressed = true;
                                    var capturedHotkey = hotkey;
                                    Task.Run(async () =>
                                    {
                                        while (capturedHotkey.IsPressed)
                                        {
                                            Application.Current.Dispatcher.Invoke(() => capturedHotkey.Callback());
                                            await Task.Delay(capturedHotkey.Interval);
                                        }
                                    });"""
)

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'w', encoding='utf-8') as f:
    f.write(content)
