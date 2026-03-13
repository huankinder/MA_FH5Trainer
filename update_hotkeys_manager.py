import re

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'r', encoding='utf-8') as f:
    content = f.read()

new_content = content.replace(
"""        catch (Exception)
        {
            // ignored
        }
        finally
        {
            s_isCheckingHotkeys = false;
        }
    }""",
"""        catch (Exception)
        {
            // ignored
        }
        finally
        {
            s_isCheckingHotkeys = false;
        }
    }

    private static CancellationTokenSource s_gamepadCts;

    private static void StartGamepadPolling()
    {
        s_gamepadCts?.Cancel();
        s_gamepadCts = new CancellationTokenSource();
        var token = s_gamepadCts.Token;

        Task.Run(async () =>
        {
            while (!token.IsCancellationRequested)
            {
                try
                {
                    XInput.XINPUT_STATE state;
                    // Poll player 1 (index 0)
                    if (XInput.GetState(0, out state) == 0) // ERROR_SUCCESS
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
                    }
                }
                catch (Exception)
                {
                    // ignored
                }

                await Task.Delay(16); // ~60 Hz
            }
        }, token);
    }
"""
)

new_content = new_content.replace(
"""            s_hookId = SetHook(s_lowLevelProc);
            if (s_hookId != IntPtr.Zero)
            {
                return true;
            }""",
"""            s_hookId = SetHook(s_lowLevelProc);
            if (s_hookId != IntPtr.Zero)
            {
                StartGamepadPolling();
                return true;
            }"""
)

new_content = new_content.replace(
"""                if (!result && error != 0)
                {
                    return false;
                }

                s_hookId = IntPtr.Zero;
                return true;""",
"""                if (!result && error != 0)
                {
                    return false;
                }

                s_hookId = IntPtr.Zero;
                s_gamepadCts?.Cancel();
                return true;"""
)

new_content = new_content.replace(
"""                s_hookId = IntPtr.Zero;
                return false;""",
"""                s_hookId = IntPtr.Zero;
                s_gamepadCts?.Cancel();
                return false;"""
)


with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/HotkeysManager.cs', 'w', encoding='utf-8') as f:
    f.write(new_content)
