write_cfgmem -format bin -size 32 -interface SPIx4 -loadbit {up 0x00900000 ./output/download.bit } -loaddata {up 0x01100000 ./output/app.bin } -checksum -force -disablebitswap -file ./output/BOOT.bin
exit
