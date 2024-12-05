# full flashed

G|(WDT(0x40400000)IPROG(0x00900000))|reset_pl(IPROG(0))
M|reset_pl(IPROG(0))

## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## 分析

上电就是G,0x00000001,第一次启动VALID(0)不是IPROG来的所以不报IPROG(2)

跳转之后M,0x00000105,由于WDT大于boot时间，所以不报fallback(1)和WTO_ERROR(3)


## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## 分析
上电就是G,0x00000001,第一次启动VALID(0)不是IPROG来的所以不报IPROG(2)

跳转之后M,0x00000105,由于WDT大于boot时间，所以不报fallback(1)和WTO_ERROR(3)

reset_pl先跳到G,0x00000505, 上一次启动是M，状态是0x00000105，只取0x05<<8, 现在启动的G状态也是0x05,VALID(0)IPROG(2), 没有设置WDT，所以不报fallback(1)和WTO_ERROR(3)，就得到0x00000505了

然后立即跳到M, 实际上也是 0x00000505, 之前G 只取0x05<<8, 现在启动的M状态也是0x05


## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```


## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
...............................................................................................................................................................................................................
Transferring execution to program @ 0x00000000


***************************
this is update image

Jul 19 2024, UTC 02:27:56
hardware ver = 0x00000001
software ver = 0x24071910
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```


# clear_elf

## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF headerStsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555
```

## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF headerStsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF headerStsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555



```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF headerStsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555



```

## 分析
上电就是G,0x00000001,第一次启动VALID(0)不是IPROG来的所以不报IPROG(2)

跳转之后M,0x00000105,由于WDT大于boot时间，所以不报fallback(1)和WTO_ERROR(3)

reset_pl先跳到G,0x00000505, 上一次启动是M，状态是0x00000105，只取0x05<<8, 现在启动的G状态也是0x05,VALID(0)IPROG(2), 没有设置WDT，所以不报fallback(1)和WTO_ERROR(3)，就得到0x00000505了

然后立即跳到M, 实际上也是 0x00000505, 之前G 只取0x05<<8, 现在启动的M状态也是0x05

# break_update_bistream

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00000105
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505

```

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00000105
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000505
isFallbacked = 0


```

# full falshed and break_update_crc

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

# clear_fsbl_update

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555

```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

Jul 19 2024, UTC 05:56:51
hardware ver = 0x00000001
software ver = 0x00000002
***************************
Start PHY autonegotiation 
Waiting for PHY to complete autonegotiation.
autonegotiation complete 
auto-negotiated link speed: 1000
Board IP: 192.168.1.10
Netmask : 255.255.255.0
Gateway : 192.168.1.1
FlashID=0x20 0xba 0x19
FCTIndex: 4 
SectSize:65536
NumSect:512
SectMask:-65536
NumPage:131072
PageSize:256
DeviceIDMemSize:25
FlashDeviceSize:33554432
ManufacturerID:32
NumDie:1

              Server   Port
-------------------- ------
          UDP Update   6789
          TCP Update   6789
             TCP CMD   5555
             UDP CMD   5555


```





