import scrapping as scrap
import podcast as pod
import translateNews as trans
from pygub import AudioSegment
import video
import youtube as yt
import time
from os import path
import os
import re
import math

def main():
    logging.basic.Config(level=logging.INFO,format='%(astime)s - %(message)s')
    if os.path.isdir("traduzidos")==False:
        os.mkdir("traduzidos")
        logging.info("Extraindo dadsos de sites")
        dHeader,dArticle = scrapscrapDataFromTheVergs()logging.info("Traduzindo textos")
        dFinal= transgetTranslatedData(dHeader, dArticle)
        fSub= open("Subtitles","w").close()
        open("mp3files","w").close()
        logging.info('Gerando abertura do podcast em MP3')
        mp3FilesList= pod.generatePodcastDialogMP3Files("abertura")
        logging.info('Gerando anúncios das notícias em MP3')
        mp3FilesList.append(pod.generateHeadlines(dFinal))
        logging.info('Adicionando música de abertura')
        fSub= open("Subtitles","a")
        fSub.write= ("\n-Música de Abertura-\n")
        fSub.write("\n")
        fSub.close()
        mp3FilesList.append("intro-mucic.mp3")