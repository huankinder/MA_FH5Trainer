using System;
using System.Runtime.InteropServices;

namespace MA_FH5Trainer.Resources.Keybinds;

internal static class XInput
{
    [StructLayout(LayoutKind.Sequential)]
    public struct XINPUT_STATE
    {
        public uint dwPacketNumber;
        public XINPUT_GAMEPAD Gamepad;
    }

    [StructLayout(LayoutKind.Sequential)]
    public struct XINPUT_GAMEPAD
    {
        public ushort wButtons;
        public byte bLeftTrigger;
        public byte bRightTrigger;
        public short sThumbLX;
        public short sThumbLY;
        public short sThumbRX;
        public short sThumbRY;
    }

    [DllImport("xinput1_4.dll", EntryPoint = "XInputGetState")]
    private static extern uint XInputGetState14(uint dwUserIndex, out XINPUT_STATE pState);

    [DllImport("xinput9_1_0.dll", EntryPoint = "XInputGetState")]
    private static extern uint XInputGetState91(uint dwUserIndex, out XINPUT_STATE pState);

    [DllImport("xinput1_3.dll", EntryPoint = "XInputGetState")]
    private static extern uint XInputGetState13(uint dwUserIndex, out XINPUT_STATE pState);

    private static int _libraryVersion = 0;

    public static uint GetState(uint dwUserIndex, out XINPUT_STATE pState)
    {
        pState = default;

        if (_libraryVersion == 0)
        {
            try
            {
                var result = XInputGetState14(dwUserIndex, out pState);
                _libraryVersion = 4;
                return result;
            }
            catch (DllNotFoundException)
            {
                try
                {
                    var result = XInputGetState91(dwUserIndex, out pState);
                    _libraryVersion = 9;
                    return result;
                }
                catch (DllNotFoundException)
                {
                    try
                    {
                        var result = XInputGetState13(dwUserIndex, out pState);
                        _libraryVersion = 3;
                        return result;
                    }
                    catch (DllNotFoundException)
                    {
                        _libraryVersion = -1;
                        return 1167; // ERROR_DEVICE_NOT_CONNECTED
                    }
                }
            }
        }

        switch (_libraryVersion)
        {
            case 4: return XInputGetState14(dwUserIndex, out pState);
            case 9: return XInputGetState91(dwUserIndex, out pState);
            case 3: return XInputGetState13(dwUserIndex, out pState);
            default: return 1167;
        }
    }
}
