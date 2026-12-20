#!/bin/sh
# İzole profil: depo içeriğini bağlantıyla kullanır, kendi veri/ klasörü olur. Gerçek ilerlemeye dokunmaz.
# Kullanım: tests/izole.sh <hedef_klasör> [sentetik_ilerleme.json]
set -e
K=$(cd "$(dirname "$0")/.." && pwd); H="$1"
rm -rf "$H"; mkdir -p "$H/veri"
for d in web icerik gorseller sayfalar kitap i18n marka; do [ -e "$K/$d" ] && ln -s "$K/$d" "$H/$d"; done
cp "$K/main.py" "$H/main.py"
[ -n "$2" ] && cp "$2" "$H/veri/ilerleme.json"
cd "$H" && exec python3 main.py --tarayicisiz
