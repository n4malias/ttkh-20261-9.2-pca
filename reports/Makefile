TEX = pdflatex -interaction=nonstopmode -halt-on-error
TARGET = BaoCao_PCA_Nhom_TTKH.pdf

all: $(TARGET)

$(TARGET): main.tex thesis-config.cls sections/*.tex
	$(TEX) main.tex
	$(TEX) main.tex
	cp main.pdf $(TARGET)

clean:
	rm -f *.aux *.log *.toc *.lof *.lot *.out *.fls *.fdb_latexmk *.synctex.gz main.pdf

.PHONY: all clean
