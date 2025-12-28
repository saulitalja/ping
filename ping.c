#include <winsock2.h>
#include <ws2tcpip.h>
#include <iphlpapi.h>
#include <icmpapi.h>
#include <stdio.h>

#pragma comment(lib, "ws2_32.lib")
#pragma comment(lib, "iphlpapi.lib")

int main(int argc, char *argv[]) {

    if (argc != 2) {
        printf("Usage: %s <ip-address>\n", argv[0]);
        return 1;
    }

    WSADATA wsa;
    WSAStartup(MAKEWORD(2,2), &wsa);

    HANDLE hIcmp = IcmpCreateFile();
    if (hIcmp == INVALID_HANDLE_VALUE) {
        printf("IcmpCreateFile failed\n");
        WSACleanup();
        return 1;
    }

    IPAddr ipaddr = inet_addr(argv[1]);
    if (ipaddr == INADDR_NONE) {
        printf("Invalid IP address: %s\n", argv[1]);
        IcmpCloseHandle(hIcmp);
        WSACleanup();
        return 1;
    }

    char sendData[] = "ping";
    char replyBuffer[1024];

    DWORD result = IcmpSendEcho(
        hIcmp,
        ipaddr,
        sendData,
        sizeof(sendData),
        NULL,
        replyBuffer,
        sizeof(replyBuffer),
        1000
    );

    if (result > 0) {
        PICMP_ECHO_REPLY reply = (PICMP_ECHO_REPLY)replyBuffer;
        printf("Reply from %s: time=%lu ms\n",
               argv[1],
               reply->RoundTripTime);
    } else {
        printf("Ping to %s failed\n", argv[1]);
    }

    IcmpCloseHandle(hIcmp);
    WSACleanup();
    return 0;
}
