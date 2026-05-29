from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

custom_stopwords = STOPWORDS.union({
    "yeah","gonna","know","make",
    "people","thing","things",
    "actually","really","okay",
    "like","just","going",
    "one","well","right",
    "said","say","saying",
    "think","looking","look",
    "need","want","using",
    "used","use","time",
    "good","bad","much",
    "lot","getting","got",
    "let","kind","sort"
})

def generate_wordcloud(text):

    wc = WordCloud(
        width=1200,
        height=500,
        background_color="black",
        max_words=100,
        stopwords=custom_stopwords
    ).generate(text)

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.imshow(wc)
    ax.axis("off")

    return fig