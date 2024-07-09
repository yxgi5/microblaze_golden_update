# microblaze 最小系统

mb时钟来自clk_wiz, 有dc有ic，通过axi_interconnect访问mig7, ddr4速率配置为2400Mbps(clk1200M),

for XCKU040-2FFVA1156I(xcku040-ffva1156-2-i)

ddr4 (MT40A512M16LY-062E) 颗粒本身 3200Mbps

vivado 里 Momory Part 选择”MT40A512M16HA-083E” 跑在 2400 Mbps, ref to AXU7EV course s1

# block design

[doc/system.pdf](doc/system.pdf)

# MicroBlaze 最小系统

# Jtag模式

可以选上 program fpga

也可以不选，先下载bitstream，再debug

# flash erase
```
dd if=/dev/zero of=BOOT.bin bs=1MiB count=8

source /opt/Xilinx/Vitis/2020.1/settings64.sh

// for fpga
program_flash -f BOOT.bin -offset 0 -flash_type mt25ql256-spi-x1_x2_x4 -erase_only -cable type xilinx_tcf
```

# output
```

***************************
Test common API.

Jul  9 2024, UTC 06:08:31
hardware ver = 0x00000001
software ver = 0x00000001
***************************
StsCode = 0x00000001
isFallbacked = 0


***************************
Test common API.

Jul  9 2024, UTC 06:08:31
hardware ver = 0x00000001
software ver = 0x00000001
***************************
StsCode = 0x00000D03
isFallbacked = 1
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03
StsCode = 0x00000D03

```