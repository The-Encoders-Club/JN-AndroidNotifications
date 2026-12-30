<div align="center">

# 🔔 Android Notifications

**Just Natsuki · v1.0.0**

<img src="https://img.shields.io/badge/Platform-Android-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android">
<img src="https://img.shields.io/badge/Engine-Ren%27Py_6.99-ff6699?style=flat-square" alt="Ren'Py 6.99">
<img src="https://img.shields.io/badge/Type-Submod-bb5599?style=flat-square" alt="Submod">
<a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square&logo=github" alt="GPL-3.0"></a>

### [📦 Download ZIP · Descargar ZIP][zip]

[<img src="docs/flags/us.svg" width="24" alt=""> English](#english)　·　[<img src="docs/flags/es.svg" width="24" alt=""> Español](#español)　·　[💬 Discord][discord]

</div>

<a name="english"></a>

# <img src="docs/flags/us.svg" width="36" alt=""> English

Tell Natsuki you're going to study and she may check in later. If you see **Reply**, you can write back without opening the game. Come back before the reminder is due and JN cancels it.

## 💌 Messages from Natsuki

| When | What to expect |
| --- | --- |
| 📚 After a goodbye | A message timed to your plans. The wording changes across nine affinity levels. |
| 🎂 On special dates | Birthday wishes, anniversaries, holidays and a reminder for Natsuki’s birthday on July 30. |
| 💬 While using other apps | At **Affectionate** or higher, Natsuki can react while JN is in a floating window or picture-in-picture. |

> 🐾 **On TikTok**<br>
> “Ooh, wait—if you find any funny cat clips, you're totally telling me about them!”

## 📲 Install and enable

> [!IMPORTANT]
> Use the **Android port of Just Natsuki with notification support**. On unsupported builds, the settings are disabled.

1. Close Just Natsuki and extract the [release ZIP][zip].
2. Copy the entire `Android Notifications` folder into `Just Natsuki/game/submods/` in public storage.
3. Allow Android notifications for JN. In **Preferences → Notifications**, turn on **Reminders**.
4. Open **Extras → Android Notifications** to adjust delays, holiday messages and follow-ups.

### 📱 App reactions

Enable **Activity** in JN’s notification preferences and **Extra app reactions** in the submod. Tap **Permissions** to grant JN usage access in Android.

**Monika After Story** · TikTok · YouTube Music · Apple Music · WhatsApp · Telegram · Messenger · Facebook

> [!TIP]
> To try a reaction, leave JN visible and keep a supported app open for a minute. Each app has its own 15-minute cooldown.

## ⏱️ Default times and replies

| Goodbye | When Natsuki writes | Reply |
| --- | --- | --- |
| Class / work | 7 h / 8 h | — |
| Study | 2 h | Yes |
| Going out / eating | 30 min / 25 min | — |
| Sleep | 06:00 local time | — |
| Chores, games and other activities | 3 h | Yes |
| Extended leave | 24 h | Yes |

> [!NOTE]
> For other goodbyes, the option to reply depends on affinity. All five Monika After Story reactions support replies. Follow-ups arrive 30 seconds apart by default and keep the original portrait.

### 🛠️ Updates and troubleshooting

Use the optional [Submod Updater Plugin][updater] or merge the new folder into the existing one.

> [!CAUTION]
> Deleting the old folder also deletes `config.json`. Back up this file before a manual update to keep your settings.

**Missing from Extras?** Look for `game/submods/Android Notifications/android_notifications.rpy`. Check for a second nested folder.

> [!WARNING]
> Two copies of the Spanish translation can prevent JN from starting. Keep only `tl/spanish/android_notifications_es.rpy` inside the submod folder.

<a name="español"></a>

# <img src="docs/flags/es.svg" width="36" alt=""> Español

Si te despides para estudiar, puede que Natsuki te escriba un par de horas después. Si aparece **Responder**, puedes contestarle desde la notificación. Si vuelves antes de la hora prevista, JN cancela el aviso.

## 💌 Mensajes de Natsuki

| Cuándo | Qué puedes recibir |
| --- | --- |
| 📚 Después de despedirte | Un mensaje según lo que te fuiste a hacer. El tono cambia a lo largo de los nueve niveles de afinidad. |
| 🎂 En fechas especiales | Felicitaciones de cumpleaños, mensajes de aniversario y avisos de días festivos. Natsuki también te recuerda su cumpleaños el 30 de julio. |
| 💬 Al usar otras apps | A partir del nivel **Affectionate**, Natsuki puede reaccionar si tienes JN en una ventana flotante o en modo imagen en imagen. |

> 🐾 **Al abrir TikTok**<br>
> «¡Ooh, espera! ¡Si encuentras videos chistosos de gatitos, me los tienes que contar!»

## 📲 Instalación y permisos

> [!IMPORTANT]
> Necesitas el **port de Just Natsuki para Android con soporte para notificaciones**. En versiones incompatibles, los controles aparecen desactivados.

1. Cierra Just Natsuki y descomprime el [ZIP de la versión 1.0.0][zip].
2. Copia la carpeta completa `Android Notifications` en `Just Natsuki/game/submods/` del almacenamiento público.
3. Permite que JN te envíe notificaciones en Android. En **Ajustes → Notificaciones**, activa **Recordatorios**.
4. Abre **Extras → Notificaciones de Android** para ajustar los tiempos, los avisos de fechas especiales y los mensajes de seguimiento.

### 📱 Reacciones a tus apps

Activa **Actividad** en los ajustes de notificaciones de JN y las reacciones a otras apps en el submod. Pulsa **Permisos** para concederle a JN acceso a los datos de uso en Android.

**Monika After Story** · TikTok · YouTube Music · Apple Music · WhatsApp · Telegram · Messenger · Facebook

> [!TIP]
> Para probar una reacción, deja JN visible y mantén abierta una app compatible durante un minuto. Cada app tiene su propia espera de 15 minutos entre avisos.

## ⏱️ Tiempos predeterminados y respuestas

| Despedida | Cuándo te escribe | Puedes responder |
| --- | --- | --- |
| Clases / trabajo | 7 h / 8 h | — |
| Estudio | 2 h | Sí |
| Salir / comer | 30 min / 25 min | — |
| Dormir | A las 06:00, hora local | — |
| Tareas domésticas, juegos y otras actividades | 3 h | Sí |
| Ausencia prolongada | 24 h | Sí |

> [!NOTE]
> En otras despedidas, la opción de responder depende de la afinidad. Puedes contestar a las cinco reacciones a Monika After Story. Por defecto, los mensajes de seguimiento llegan cada 30 segundos y conservan el retrato inicial.

### 🛠️ Actualizaciones y problemas frecuentes

Usa el [Submod Updater Plugin][updater] o combina la carpeta nueva con la anterior.

> [!CAUTION]
> Si borras la carpeta anterior, también eliminas `config.json`. Guarda una copia de este archivo antes de actualizar manualmente para conservar tus ajustes.

**¿No aparece en Extras?** Comprueba que exista `game/submods/Android Notifications/android_notifications.rpy` y que no hayas duplicado la carpeta al descomprimir.

> [!WARNING]
> Dos copias de la traducción pueden impedir que JN se inicie. Dentro del submod, conserva únicamente la copia de `android_notifications_es.rpy` que está en `tl/spanish/`.

<div align="center">

## 💗 The Encoders Club

Unofficial Just Natsuki submod based on [MAS-AndroidNotifications](https://github.com/The-Encoders-Club/MAS-AndroidNotifications).<br>
Submod no oficial de Just Natsuki adaptado de la versión para MAS.

[💬 Discord][discord] · [📖 Developer notes · Guía técnica](docs/DEVELOPMENT.md) · [📜 GPL-3.0](LICENSE)

</div>

[zip]: https://github.com/The-Encoders-Club/JN-AndroidNotifications/releases/download/v1.0.0/JN-AndroidNotifications-1.0.0.zip
[updater]: https://github.com/The-Encoders-Club/JN-SubmodUpdaterPlugin
[discord]: https://discord.gg/v8RzNxeZ5m
