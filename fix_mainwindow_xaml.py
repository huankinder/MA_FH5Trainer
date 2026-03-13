import re

with open('MA_FH5Trainer/MA_FH5Trainer/Views/Windows/MainWindow.xaml', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
"""                    <Grid>
                        <Grid.ColumnDefinitions>
                            <ColumnDefinition Width="*"/>
                            <ColumnDefinition Width="Auto"/>
                        </Grid.ColumnDefinitions>

                        <Border CornerRadius="{StaticResource ControlCornerRadius}" Padding="2"
                                Margin="0 4 0 0"
                                HorizontalAlignment="Stretch"
                                Background="{Binding Theming.DarkerColour, Mode=OneWay}">

                            <mah:HotKeyBox
                                x:Name="HotKeyBox"
                                BorderThickness="0"
                                mah:TextBoxHelper.Watermark="None"
                                HorizontalAlignment="Stretch"
                                HotKey="{Binding ViewModel.SelectedHotkey.Hotkey, Mode=OneWay}"
                                IsEnabled="{Binding ViewModel.HotkeysEnabled, Mode=OneWay}"
                                Background="{Binding Theming.DarkerColour, Mode=OneWay}"
                                mah:ControlsHelper.CornerRadius="{StaticResource ControlCornerRadius}"/>

                        </Border>

                        <Button Content="SET"
                                Margin="8 4 0 0"
                                Grid.Column="1"
                                x:Name="set"
                                DataContext="{Binding ViewModel.SelectedHotkey}"
                                Click="ButtonBase_OnClick"
                                mah:ControlsHelper.FocusBorderThickness="0"
                                mah:ControlsHelper.CornerRadius="{StaticResource ControlCornerRadius}"
                                Background="{DynamicResource MahApps.Brushes.AccentBase}"
                                BorderBrush="{DynamicResource MahApps.Brushes.AccentBase}"/>

                    </Grid>""",
"""                    <Grid>
                        <Grid.RowDefinitions>
                            <RowDefinition Height="Auto"/>
                            <RowDefinition Height="Auto"/>
                            <RowDefinition Height="Auto"/>
                        </Grid.RowDefinitions>
                        <Grid.ColumnDefinitions>
                            <ColumnDefinition Width="*"/>
                            <ColumnDefinition Width="Auto"/>
                        </Grid.ColumnDefinitions>

                        <Border Grid.Row="0" Grid.Column="0" CornerRadius="{StaticResource ControlCornerRadius}" Padding="2"
                                Margin="0 4 0 0"
                                HorizontalAlignment="Stretch"
                                Background="{Binding Theming.DarkerColour, Mode=OneWay}">

                            <mah:HotKeyBox
                                x:Name="HotKeyBox"
                                BorderThickness="0"
                                mah:TextBoxHelper.Watermark="None"
                                HorizontalAlignment="Stretch"
                                HotKey="{Binding ViewModel.SelectedHotkey.Hotkey, Mode=OneWay}"
                                IsEnabled="{Binding ViewModel.HotkeysEnabled, Mode=OneWay}"
                                Background="{Binding Theming.DarkerColour, Mode=OneWay}"
                                mah:ControlsHelper.CornerRadius="{StaticResource ControlCornerRadius}"/>

                        </Border>

                        <Label Grid.Row="1" Grid.Column="0" Grid.ColumnSpan="2" Padding="0"
                               FontSize="13.5"
                               FontWeight="Bold"
                               Margin="0 4 0 0"
                               Content="Gamepad Button"/>

                        <ComboBox Grid.Row="2" Grid.Column="0"
                                  x:Name="GamepadComboBox"
                                  BorderThickness="0"
                                  Margin="0 4 0 0"
                                  ItemsSource="{Binding ViewModel.GamepadButtons}"
                                  SelectedItem="{Binding ViewModel.SelectedHotkey.GamepadButton, Mode=TwoWay}"
                                  IsEnabled="{Binding ViewModel.HotkeysEnabled, Mode=OneWay}"
                                  Background="{Binding Theming.DarkerColour, Mode=OneWay}"
                                  mah:ControlsHelper.CornerRadius="{StaticResource ControlCornerRadius}"/>

                        <Button Content="SET"
                                Margin="8 4 0 0"
                                Grid.Row="2"
                                Grid.Column="1"
                                x:Name="set"
                                DataContext="{Binding ViewModel.SelectedHotkey}"
                                Click="ButtonBase_OnClick"
                                mah:ControlsHelper.FocusBorderThickness="0"
                                mah:ControlsHelper.CornerRadius="{StaticResource ControlCornerRadius}"
                                Background="{DynamicResource MahApps.Brushes.AccentBase}"
                                BorderBrush="{DynamicResource MahApps.Brushes.AccentBase}"/>

                    </Grid>"""
)

with open('MA_FH5Trainer/MA_FH5Trainer/Views/Windows/MainWindow.xaml', 'w', encoding='utf-8') as f:
    f.write(content)
