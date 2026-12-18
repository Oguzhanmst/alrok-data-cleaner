from dosya_islemleri import dosya_yolu_al


def main():
    print("=" * 40)
    print("        VERİ TEMİZLEYİCİ")
    print("=" * 40)

    yol = dosya_yolu_al()

    if yol is None:
        print("Görüşmek üzere! 👋")
        return

    print(f"\n✅ Dosya bulundu: {yol.name}")
    print(f"   Klasör : {yol.parent}")
    print(f"   Uzantı : {yol.suffix}")


if __name__ == "__main__":
    main()