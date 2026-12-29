---
title: "Komut Satırı Araçları"
---

Python kodu yazmaya başlamadan önce terminali rahatça kullanabilmeniz gerekir. Eğitim boyunca ortamları etkinleştirmek, betikleri çalıştırmak ve dosyaları yönetmek için terminali kullanacaksınız. İşte sık sık kullanacağınız komutlar.

::: {.callout-tip appearance="simple"}
## Bu sayfadaki en önemli komut

`man <command>` (veya `<command> --help`): Aşağıdaki her komutun bir kılavuzu var. Emin olmadığınızda internette aramadan önce komutun kendi yardımına bakın.
:::

## Yardım alma

| Komut | Ne işe yarar? |
|---|---|
| `man ls` | `ls` komutunun kılavuz sayfasını açar (çıkmak için `q` tuşuna basın) |
| `ls --help` | Kılavuzu açmadan kısa bir kullanım özeti gösterir |
| `which python` | `python` yazdığınızda hangi çalıştırılabilir dosyanın devreye girdiğini gösterir |

## Dizinler arasında gezinme

| Komut | Ne işe yarar? |
|---|---|
| `pwd` | Bulunduğunuz dizini gösterir, yani “Neredeyim?” sorusunu yanıtlar |
| `ls` | Bulunduğunuz dizindeki dosyaları listeler |
| `ls -la` | Adı `.` ile başlayan gizli dosyalar da dahil olmak üzere tüm dosyaları ayrıntılarıyla listeler |
| `cd <path>` | Başka bir dizine geçer |
| `cd ..` | Bir üst dizine çıkar |
| `cd ~` | Ev dizininize gider |

## Dosya ve dizinlerle çalışma

| Komut | Ne işe yarar? |
|---|---|
| `cat <file>` | Bir dosyanın içeriğini ekrana yazdırır |
| `less <file>` | Bir dosyanın içeriğinde gezinmenizi sağlar (çıkmak için `q` tuşuna basın) |
| `mkdir <name>` | Yeni bir dizin oluşturur |
| `touch <file>` | Boş bir dosya oluşturur |
| `cp <source> <destination>` | Bir dosyayı kopyalar |
| `mv <source> <destination>` | Bir dosyayı taşır veya yeniden adlandırır |
| `rm <file>` | Bir dosyayı siler. İşlem geri alınamaz, dosya çöp kutusuna da gitmez. Dikkatli olun |
| `rm -r <dir>` | Bir dizini içindeki her şeyle birlikte siler. Burada iki kat dikkatli olun |

## Arama

| Komut | Ne işe yarar? |
|---|---|
| `grep "text" <file>` | Bir dosyanın içinde belirli bir metni arar |
| `find . -name "*.py"` | Bulunduğunuz dizinden başlayarak adı belirtilen kalıba uyan dosyaları arar |

## İlk günden işinize yarayacak kısayollar

| Kısayol / Komut | Ne işe yarar? |
|---|---|
| `Tab` | Dosya ve dizin adlarını otomatik tamamlar. Sık kullanın, yazım hatalarını önler |
| `↑` / `↓` | Önceki komutlar arasında gezinmenizi sağlar |
| `Ctrl + C` | O anda çalışan işlemi durdurur |
| `Ctrl + R` | Komut geçmişinizde arama yapar |
| `clear` | Terminal ekranını temizler |
| `history` | Son çalıştırdığınız komutları listeler |

## Komutları birleştirme

| Sözdizimi | Ne işe yarar? |
|---|---|
| `command1 \| command2` | Boru operatörü, `command1` komutunun çıktısını `command2` komutuna girdi olarak aktarır |
| `command > file.txt` | Çıktıyı bir dosyaya yönlendirir (varsa dosyanın içeriğinin üzerine yazar) |
| `command >> file.txt` | Çıktıyı bir dosyaya yönlendirir (dosyanın sonuna ekler) |

::: {.callout-note appearance="simple"}
## Alıştırma

Bir terminal açın, `cd` ile bu deponun dizinine geçin ve `ls -la`, `cat README.md`, `man ls` ve `history` komutlarını deneyin.
:::
