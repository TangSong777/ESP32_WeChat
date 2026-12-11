#pragma once
#include <WiFi.h>

#if __has_include("DeviceNetwork.local.h")
#include "DeviceNetwork.local.h"
#else
#include "DeviceNetwork.example.h"
#endif

namespace DeviceNetwork {
inline void startWifi() {
    WiFi.mode(WIFI_STA);
    if (WifiSsid[0])
        WiFi.begin(WifiSsid, WifiPassword);
    else
        WiFi.begin();
}
}
