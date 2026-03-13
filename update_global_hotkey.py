import re

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/GlobalHotkey.cs', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
"""    public ModifierKeys Modifier { get; set; }
    public Key Key{ get; set; }

    public bool IsPressed { get; set; }
    public bool CanExecute { get; set; }
    public int Interval { get; set; }

    [ObservableProperty]
    private HotKey _hotkey = new(Key.None);

    public GlobalHotkey(string name, ModifierKeys modifier, Key key, Action callback, int interval = 250, bool canExecute = false)
    {
        Name = name;
        Modifier = modifier;
        Key = key;
        Callback = callback;
        Interval = interval;
        CanExecute = canExecute;
    }

    private class HotkeyData
    {
        public HotkeyData(string modifier, string key)
        {
            Modifier = modifier;
            Key = key;
        }

        public string Modifier { get; set; }
        public string Key { get; set; }
    }

    public void Save()
    {
        var data = new HotkeyData(Modifier.ToString(),Key.ToString());
        string json = JsonSerializer.Serialize(data);""",
"""    public ModifierKeys Modifier { get; set; }
    public Key Key{ get; set; }

    [ObservableProperty]
    private GamepadButton _gamepadButton = GamepadButton.None;

    public bool IsPressed { get; set; }
    public bool CanExecute { get; set; }
    public int Interval { get; set; }

    [ObservableProperty]
    private HotKey _hotkey = new(Key.None);

    public GlobalHotkey(string name, ModifierKeys modifier, Key key, Action callback, int interval = 250, bool canExecute = false)
    {
        Name = name;
        Modifier = modifier;
        Key = key;
        Callback = callback;
        Interval = interval;
        CanExecute = canExecute;
    }

    private class HotkeyData
    {
        public HotkeyData(string modifier, string key, string gamepadButton)
        {
            Modifier = modifier;
            Key = key;
            GamepadButton = gamepadButton;
        }

        public string Modifier { get; set; }
        public string Key { get; set; }
        public string GamepadButton { get; set; }
    }

    public void Save()
    {
        var data = new HotkeyData(Modifier.ToString(), Key.ToString(), GamepadButton.ToString());
        string json = JsonSerializer.Serialize(data);"""
)

content = content.replace(
"""        if (Enum.TryParse(data.Key, out Key key))
        {
            Key = key;
        }

        Hotkey = new HotKey(Key, Modifier);
    }""",
"""        if (Enum.TryParse(data.Key, out Key key))
        {
            Key = key;
        }

        if (data.GamepadButton != null && Enum.TryParse(data.GamepadButton, out GamepadButton gamepadBtn))
        {
            GamepadButton = gamepadBtn;
        }

        Hotkey = new HotKey(Key, Modifier);
    }"""
)

with open('MA_FH5Trainer/MA_FH5Trainer/Resources/Keybinds/GlobalHotkey.cs', 'w', encoding='utf-8') as f:
    f.write(content)
