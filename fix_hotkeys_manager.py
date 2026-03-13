import re

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the GamepadButton enum check and loop
content = content.replace(
"""                    if (XInput.GetState(0, out state) == 0) // ERROR_SUCCESS
                    {
                        var buttons = state.Gamepad.wButtons;

                        foreach (var hotkey in s_hotkeys)
                        {
                            if (hotkey.GamepadButton != GamepadButton.None && hotkey.CanExecute)
                            {
                                bool isPressed = (buttons & (ushort)hotkey.GamepadButton) == (ushort)hotkey.GamepadButton;

                                if (isPressed)
                                {
                                    if (!hotkey.IsPressed)
                                    {
                                        hotkey.IsPressed = true;
                                        _ = Task.Run(async () =>
                                        {
                                            while (hotkey.IsPressed)
                                            {
                                                Application.Current.Dispatcher.Invoke(() => hotkey.Callback());
                                                await Task.Delay(hotkey.Interval);
                                            }
                                        });
                                    }
                                }
                                else
                                {
                                    hotkey.IsPressed = false;
                                }
                            }
                        }
                    }""",
"""                    if (XInput.GetState(0, out state) == 0) // ERROR_SUCCESS
                    {
                        var buttons = state.Gamepad.wButtons;

                        foreach (var hotkey in s_hotkeys)
                        {
                            if (hotkey.GamepadButton != GamepadButton.None && hotkey.CanExecute)
                            {
                                bool isPressed = (buttons & (ushort)hotkey.GamepadButton) == (ushort)hotkey.GamepadButton;

                                if (isPressed && !hotkey.IsPressed)
                                {
                                    hotkey.IsPressed = true;
                                    Task.Run(async () =>
                                    {
                                        while (hotkey.IsPressed)
                                        {
                                            Application.Current.Dispatcher.Invoke(() => hotkey.Callback());
                                            await Task.Delay(hotkey.Interval);
                                        }
                                    });
                                }
                                else if (!isPressed && hotkey.IsPressed)
                                {
                                    hotkey.IsPressed = false;
                                }
                            }
                        }
                    }"""
)

# Add System.Threading using if not exists
if "using System.Threading;" not in content:
    content = "using System.Threading;\n" + content

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'w', encoding='utf-8') as f:
    f.write(content)
