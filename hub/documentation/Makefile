# makefile for latex report of game hub by ramit goyal and pranav raj 
# Runs pdflatex twice for proper functioning

name = report

.PHONY: all clean

all: $(REPORT).pdf

$(REPORT).pdf: $(name).tex
	pdflatex $(name).tex
	pdflatex $(name).tex

clean:
	rm -f $(name).aux $(name).log $(name).toc $(name).out
