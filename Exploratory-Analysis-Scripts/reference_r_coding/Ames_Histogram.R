library(ggplot2)
g<-ggplot(data= ANALYSIS, aes(x=SalePrice))    #Basic GGPlot Input
g+geom_histogram(binwidth = 20000, fill = "lightblue")+ #Creating Histogram, Decreasing the size of "bins" and changing color
  scale_x_continuous(breaks=seq(0,800000,by=100000))+ #Increasing the X Axis Scale
  labs(title="Ames Sales Price Histogram", x = "Sales Price ($)", y ="Frequency") #Labels
ggsave("Ames Histogram.png", width = 10, height = 8, dpi = 300)  #Saving as Image
