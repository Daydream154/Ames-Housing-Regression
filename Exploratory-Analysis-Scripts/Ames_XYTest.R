options(scipen=999) #make values not in scientific notation
png("simpleplot.png", width = 500, height = 500, res = 100) 
plot(AMES_FINAL$Gr_Liv_Area, AMES_FINAL$SalePrice, #plot data
     main = "Living Area vs. Sale Price",  #main title
     xlab = "Above Ground Living Area (sq foot)", ylab ="Sale Price", #x and y labels
     pch = 4, col = "turquoise") #set colors of and types of points
dev.off()
