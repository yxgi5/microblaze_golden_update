```

source /opt/Xilinx/Vitis/2020.1/settings64.sh

program_flash -f timer2.bin -offset 0x01400000 -flash_type mt25ql256-spi-x1_x2_x4 -verify -cable type xilinx_tcf url TCP:127.0.0.1:3121
program_flash -f timer2.bin -offset 0x01400000 -flash_type mt25ql256-spi-x1_x2_x4 -verify -erase_only -cable type xilinx_tcf url TCP:127.0.0.1:3121


cat timer2.bin >> app.bin 

program_flash -f app.bin -offset 0x01200000 -flash_type mt25ql256-spi-x1_x2_x4 -verify -cable type xilinx_tcf url TCP:127.0.0.1:3121
program_flash -f app.bin -offset 0x01200000 -flash_type mt25ql256-spi-x1_x2_x4 -verify -erase_only -cable type xilinx_tcf url TCP:127.0.0.1:3121
```
