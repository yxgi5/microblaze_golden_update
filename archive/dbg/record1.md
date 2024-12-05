# full flashed
only check FALLBACK_0(1)
G|(WDT(0x40400000)IPROG(0x00900000))|reset_pl(IPROG(0))
M|reset_pl(IPROG(0))

## POR

```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
................................................................................................................................................................................................................
Transferring execution to program @ 0x00000000
StsCode = 0x00000105


***************************
this is update image

```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
................................................................................................................................................................................................................
Transferring execution to program @ 0x00000000
StsCode = 0x00000505


***************************
this is update image

```

## reset_pl
```
StsCode = 0x00000505
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
................................................................................................................................................................................................................
Transferring execution to program @ 0x00000000
StsCode = 0x00000505


***************************
this is update image

```


# clear_elf

## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF header

StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## POR
```
StsCode = 0x00000001
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF header

StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF header

StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF header

StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF header

StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0

SPI ELF Bootloader
 StsCode = 00000004
Copying ELF image from SPI flash @ 0x01200000 to RAM
 sizeof(hdr) = 00000034
Invalid ELF header

StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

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

```

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
StsCode = 0x00000D03
isFallbacked = 1


***************************
this is golden image

```

# full flashed and break_update_crc

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

```

## POR
```
StsCode = 0x00000001
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

```

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
StsCode = 0x00002503
isFallbacked = 1


***************************
this is golden image

```


# flash update_broken.bin then reset_pl

## reset_pl
```
StsCode = 0x00000305
isFallbacked = 0
```

## POR
```
StsCode = 0x00000001
isFallbacked = 0
```


# full flashed then clear_fsbl_update, then flash update_broken.bin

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

```




