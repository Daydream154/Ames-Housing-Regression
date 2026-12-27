library(reshape2)
library(ggplot2)

corr <- cor(AMES_FINAL) #creating correlation of every variable
melted <- melt(corr) #using reshape2 package to "melt" correlations into something more readable for ggplot
ggp <- ggplot(data=melted, aes(x= Var1, y= Var2, fill=value)) #creating initial ggplot info
ggp+geom_tile()+theme_minimal()+
  theme(axis.text.x = element_text(angle = 45, hjust = 1), axis.text.y = element_text(hjust = 1))+ #changing angle of x axis values
  scale_fill_gradient2(low = "black", mid = "orange", high = "red", midpoint = 0)+ #colors for heat map
  geom_text(aes(label = round(value, 2)), color = "black", size = 2)+ #making correlation values readable
  labs(title= "Ames Correlation Heat Map", x = NULL, y = NULL) #making labels for the graph
ggsave("heatmap.png", width = 10, height = 8, dpi = 300)
