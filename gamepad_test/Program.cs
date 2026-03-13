using System;
using System.Threading;
using Windows.Gaming.Input;

class Program {
    static void Main() {
        Console.WriteLine("Gamepads: " + Gamepad.Gamepads.Count);
        Console.WriteLine("RawGameControllers: " + RawGameController.RawGameControllers.Count);
    }
}
