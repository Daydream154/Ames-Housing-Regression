options(scipen=999) #make values not in scientific notation
png("simpleplot.png", width = 800, height = 500, res = 100) 
plot(AMES_FINAL$Gr_Liv_Area, AMES_FINAL$SalePrice, #plot data
     main = "Living Area vs. Sale Price",  #main title
     xlab = "Above Ground Living Area (sq foot)", ylab ="Sale Price", #x and y labels
     pch = 4, col = "turquoise", axes= FALSE) #set colors of and types of points
     
x_ticks = seq(0, 6500, by = 500)
y_ticks = seq(0, 800000, by = 100000)
axis(side = 1, at = x_ticks)
axis(side = 2, at = y_ticks,
     labels = paste0("$", format(y_ticks, big.mark = ",")),
     las = 1)
box()
dev.off()
