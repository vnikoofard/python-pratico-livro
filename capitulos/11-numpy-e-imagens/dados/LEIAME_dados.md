# Imagens do Capítulo 11

| Arquivo | Conteúdo | Origem | Licença ou termos | Observação |
|---|---|---|---|---|
| `grace_hopper.jpg` | retrato oficial de Grace Hopper, 512 × 600 pixels, RGB | fotografia oficial da Marinha dos EUA (1984); cópia do arquivo distribuído com o Matplotlib (`matplotlib/mpl-data/sample_data/grace_hopper.jpg`, também em `matplotlib.cbook.get_sample_data("grace_hopper.jpg")`) | domínio público (obra do governo federal dos EUA) | usada nas Seções 11.4 a 11.10, nas Figuras 11.2, 11.3, 11.5, 11.7 e 11.8 e no caderno. Copiada em 21/12/2026. |
| `jarra.jpg` | foto de uma jarra decorada, 800 × 601 pixels, gravada "deitada" | notas de aula do autor (`interno/notas_originais/image/jarra.jpg`, 4624 × 3472, tirada com celular em 02/06/2020); reduzida com o Pillow, qualidade JPEG 85, sem os metadados EXIF | licença a confirmar | usada só para mostrar a rotação com `np.rot90` (Seção 11.5, Figura 11.3). O original tem a marca EXIF de orientação 6 (girar 90° no sentido horário), que o `plt.imread` ignora: é por isso que a foto aparece deitada. |

As fotos das notas `parrot.jpg`, `arvore.jpg` e `2.jpg` (origem e licença desconhecidas) **não** foram
usadas; a foto do papagaio foi substituída pelo retrato de Grace Hopper. Os diagramas das notas
(`numpy.png`, `RGB-color-model.jpg`, `convolutions_*.png`, `cnn1.png`) não foram copiados: as Figuras
11.1, 11.2 (primeiro painel) e 11.6 foram refeitas com Matplotlib e NumPy em `gerar_figuras.py`.
