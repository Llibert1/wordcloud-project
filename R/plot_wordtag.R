# Libraries
library(wordcloud2)
library(htmlwidgets)

# Load data
df <- read.csv("../python/output/wordcloud_ready.csv", stringsAsFactors = FALSE)

# Wordcloud2
wc <- wordcloud2(
  data = df,
  size = 0.5,                
  color = 'random-dark',    
  shape = 'circle',         
  rotateRatio = 0.35,      
  minSize = 0          
)

# Save
saveWidget(wc, "output/wordcloud.html", selfcontained = TRUE)