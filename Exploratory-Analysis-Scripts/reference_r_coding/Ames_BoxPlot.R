library(ggplot2)
gg<-ggplot(data= ANALYSIS, aes(x=SalePrice))  #Basic GGPlot Input
gg+geom_boxplot(fill = "lightblue")+  #Creating of Boxplot and changing colors
  scale_x_continuous(breaks=seq(0,800000,by=100000))+ #Increasing the X Axis Scale
  labs(title= "Ames Sales Box Plot", x = "Sales Price ($)")      #Labels
ggsave("Ames BoxPlot.png", width = 10, height = 8, dpi = 300) #Saving as Image