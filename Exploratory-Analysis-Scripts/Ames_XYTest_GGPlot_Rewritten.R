library(ggplot2)
library(scales)

ggplot(AMES_FINAL, aes(Gr_Liv_Area, SalePrice)) +
  geom_point(shape = 4, color = "#008080", alpha = 0.6) +
  scale_y_continuous(labels = dollar, breaks = seq(0, 800000, 100000)) +
  scale_x_continuous(breaks = seq(0, 6000, 500)) +
  coord_cartesian(xlim = c(0, 6000), ylim = c(0, 800000)) +
  labs(title = "Living Area vs. Sale Price",
       x = "Above Ground Living Area (sq ft)", y = "Sale Price ($)") +
  theme_minimal() +
  theme(plot.title = element_text(hjust = 0.5),
        axis.line = element_line(color = "black", linewidth = 0.6),
        panel.grid.major = element_line(linetype = "dashed", color = "grey80"),
        panel.grid.minor = element_blank())

ggsave("simpleplot.png", width = 9.25, height = 5.5, dpi = 200)
dev.off()