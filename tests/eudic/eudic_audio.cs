using System;
using System.Runtime.InteropServices;

public static class EudicAudio
{
    private const uint InProcessServer = 1;

    public static float PeakForProcesses(int[] processIds)
    {
        var devices = (IDeviceEnumerator)new DeviceEnumerator();
        try
        {
            var device = devices.GetDefaultAudioEndpoint(DataFlow.Render, Role.Multimedia);
            try
            {
                var managerId = typeof(ISessionManager).GUID;
                var manager = (ISessionManager)device.Activate(ref managerId, InProcessServer, IntPtr.Zero);
                try
                {
                    return ReadSessionPeak(manager, processIds);
                }
                finally { Marshal.ReleaseComObject(manager); }
            }
            finally { Marshal.ReleaseComObject(device); }
        }
        finally { Marshal.ReleaseComObject(devices); }
    }

    private static float ReadSessionPeak(ISessionManager manager, int[] processIds)
    {
        var sessions = manager.GetSessionEnumerator();
        try
        {
            float peak = 0;
            int count = sessions.GetCount();
            for (int index = 0; index < count; index++)
            {
                var session = (ISessionControl)sessions.GetSession(index);
                try
                {
                    if (Array.IndexOf(processIds, session.GetProcessId()) >= 0)
                    {
                        var meter = (IAudioMeter)(object)session;
                        peak = Math.Max(peak, meter.GetPeakValue());
                    }
                }
                finally { Marshal.ReleaseComObject(session); }
            }
            return peak;
        }
        finally { Marshal.ReleaseComObject(sessions); }
    }

    private enum DataFlow { Render }
    private enum Role { Console, Multimedia }

    [ComImport, Guid("BCDE0395-E52F-467C-8E3D-C4579291692E")]
    private class DeviceEnumerator { }

    // Unused methods reserve their slots in the native COM interfaces.
    [ComImport, Guid("A95664D2-9614-4F35-A746-DE8DB63617E6"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IDeviceEnumerator
    {
        void EnumAudioEndpoints();
        IDevice GetDefaultAudioEndpoint(DataFlow flow, Role role);
    }

    [ComImport, Guid("D666063F-1587-4E43-81F1-B948E807363F"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IDevice
    {
        [return: MarshalAs(UnmanagedType.IUnknown)]
        object Activate(ref Guid id, uint context, IntPtr parameters);
    }

    [ComImport, Guid("77AA99A0-1BD6-484F-8BC7-2C654C9A9B6F"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface ISessionManager
    {
        void GetAudioSessionControl();
        void GetSimpleAudioVolume();
        ISessionEnumerator GetSessionEnumerator();
    }

    [ComImport, Guid("E2F5BB11-0570-40CA-ACDD-3AA01277DEE8"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface ISessionEnumerator
    {
        int GetCount();
        [return: MarshalAs(UnmanagedType.IUnknown)]
        object GetSession(int index);
    }

    [ComImport, Guid("BFB7FF88-7239-4FC9-8FA2-07C950BE9C6D"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface ISessionControl
    {
        void GetState();
        void GetDisplayName();
        void SetDisplayName();
        void GetIconPath();
        void SetIconPath();
        void GetGroupingParam();
        void SetGroupingParam();
        void RegisterAudioSessionNotification();
        void UnregisterAudioSessionNotification();
        void GetSessionIdentifier();
        void GetSessionInstanceIdentifier();
        int GetProcessId();
    }

    [ComImport, Guid("C02216F6-8C67-4B5B-9D00-D008E73E0064"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IAudioMeter
    {
        float GetPeakValue();
    }
}
