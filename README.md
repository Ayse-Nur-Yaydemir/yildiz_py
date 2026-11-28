# yildiz_py — Kaplumbağayla Yıldız Çizme

ROS 2 Humble ve `turtlesim` kullanarak Python ile kaplumbağanın 5 köşeli yıldız çizmesini sağlayan ROS 2 paketi.

## Ödev Özeti

Node şu adımları gerçekleştirir:

1. Başlangıçta `go_to_goal` ile kaplumbağayı **(3.0, 3.0)** noktasına götürür ve yönünü **0°** olarak ayarlar.
2. Çizime başlamadan önce `/clear` servisini çağırarak ekranı temizler.
3. Kaplumbağa 5 kez 4 birim ileri gider ve her hareketten sonra 144° sola döner.
4. Bu işlemler sonucunda 5 köşeli yıldız çizilir.
5. Kenar uzunluğu `kenar` parametresi ile değiştirilebilir. Varsayılan değer `4.0`'dır.

## Gereksinimler

- Ubuntu 22.04
- ROS 2 Humble
- Python 3
- `rclpy`
- `geometry_msgs`
- `turtlesim`
- `std_srvs`

## Kurulum

Öncelikle ROS 2 çalışma alanının `src` klasörüne gidilir:

```bash
cd ~/ros2_ws/src
```

GitHub deposu klonlanır:

```bash
git clone https://github.com/KULLANICI_ADI/yildiz_py.git
```

Çalışma alanına dönülerek paket derlenir:

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
```

Derleme sonrasında ortam etkinleştirilir:

```bash
source install/setup.bash
```

## Çalıştırma

**Terminal 1 — TurtleSim başlatılır:**

```bash
source /opt/ros/humble/setup.bash
ros2 run turtlesim turtlesim_node
```

**Terminal 2 — Yıldız çizen node çalıştırılır:**

```bash
cd ~/ros2_ws
source install/setup.bash
ros2 run yildiz_py yildiz_ciz
```

### Kenar Uzunluğunu Değiştirme

Yıldızın kenar uzunluğunu değiştirmek için `kenar` parametresi kullanılabilir.

Örneğin:

```bash
ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=2.5
```

Parametre belirtilmediğinde varsayılan olarak `4.0` değeri kullanılır.

## Paket Yapısı

```text
yildiz_py/
├── package.xml
├── setup.py
├── setup.cfg
├── resource/
│   └── yildiz_py
├── yildiz_py/
│   ├── __init__.py
│   └── yildiz_ciz.py
├── yildiz.jpeg
├── .gitignore
└── README.md
```

## Nasıl Çalışır?

| Adım | Açıklama |
|---|---|
| `go_to_goal` | Kaplumbağa (3.0, 3.0) konumuna gider ve yönü 0° olarak ayarlanır. |
| `/clear` servisi | Çizime başlamadan önce TurtleSim ekranını temizler. |
| İleri hareket | `geometry_msgs/Twist` kullanılarak `/turtle1/cmd_vel` topic'ine hız komutu gönderilir. |
| Dönüş | Her kenardan sonra 144° sola dönüş yapılır. |
| Tekrar | İleri gitme ve dönme işlemi 5 kez tekrarlanır. |
| Parametre | `kenar` parametresi ile yıldızın kenar uzunluğu değiştirilebilir. |

5 köşeli yıldızın çizilebilmesi için kaplumbağa her kenardan sonra 144° dönerek ilerler. Beş tekrar sonunda yıldız çizimi tamamlanır.

## Ekran Görüntüsü

Kaplumbağanın TurtleSim ortamında çizdiği 5 köşeli yıldız:

![TurtleSim Yıldız Çizimi](Screenshot%20from%202026-11-28%2013-18-41.png)
