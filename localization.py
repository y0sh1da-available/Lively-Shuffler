"""Central language catalog; add a locale name and message map to extend it."""

import re
from functools import lru_cache
from string import Formatter


LANGUAGE_NAMES = {
    "EN": "English",
    "VN": "Tiếng Việt",
}

TRANSLATIONS = {
    "VN": {
        "● Active": "● Đang chạy",
        "● Lively.exe detected": "● Đã tìm thấy Lively.exe",
        "● Lively.exe not found": "● Không tìm thấy Lively.exe",
        "CURRENT ACTIVE WALLPAPER": "HÌNH NỀN ĐANG DÙNG",
        "Loading...": "Đang tải...",
        "📁 Open Folder": "📁 Mở thư mục",
        "⏮ Previous": "⏮ Trước",
        "⏭ Next": "⏭ Tiếp",
        "⏸ Pause Shuffle": "⏸ Tạm dừng",
        "▶ Resume Shuffle": "▶ Tiếp tục",
        "TARGET SCREEN": "MÀN HÌNH ĐÍCH",
        "All Screens (Simultaneous)": "Tất cả màn hình",
        "SHUFFLE MODE": "CHẾ ĐỘ XÁO TRỘN",
        "🔀 Random": "🔀 Ngẫu nhiên",
        "🔁 Sequential": "🔁 Tuần tự",
        "TIMER INTERVAL": "KHOẢNG THỜI GIAN",
        "NIGHT MODE (AUTO-PAUSE)": "CHẾ ĐỘ BAN ĐÊM (TỰ ĐỘNG DỪNG)",
        "Pause shuffling at night": "Tạm dừng xáo trộn ban đêm",
        "From:": "Từ:",
        "To:": "Đến:",
        "Start with Windows": "Khởi động cùng Windows",
        "Open dashboard at startup": "Mở bảng điều khiển khi khởi động",
        "Wallpaper Library": "Thư viện hình nền",
        "+ Add Folder": "+ Thêm thư mục",
        "🔄 Rescan": "🔄 Quét lại",
        "Change...": "Đổi...",
        "Locate...": "Tìm...",
        "No wallpaper active": "Chưa có hình nền đang hoạt động",
        "Wallpaper": "Hình nền",
        "● ACTIVE NOW": "● ĐANG DÙNG",
        "● Paused": "● Đã tạm dừng",
        "Language:": "Ngôn ngữ:",
        "💖 Donate": "💖 Quyên góp",
        "Check for updates": "Kiểm tra cập nhật",
        "Checking for updates...": "Đang kiểm tra cập nhật...",
        "Update check runs automatically": "Tự động kiểm tra cập nhật khi mở ứng dụng",
        "Update check failed — use the button to retry.": "Không thể kiểm tra cập nhật — nhấn nút để thử lại.",
        "Select Folder Containing Wallpapers or Videos": "Chọn thư mục chứa hình nền hoặc video",
        "Locate Lively Executable (Lively.exe or livelycu.exe)": "Tìm tệp thực thi Lively (Lively.exe hoặc livelycu.exe)",
        "Lively Executable": "Tệp thực thi Lively",
        "Executable Files": "Tệp thực thi",
        "All Files": "Tất cả tệp",
        "No wallpapers found": "Không tìm thấy hình nền",
        "None": "Không có",
        "Paused": "Đã tạm dừng",
        "🌙 Night Mode Active ({start} - {end})": "🌙 Chế độ ban đêm đang bật ({start} - {end})",
        "Every {interval}": "Mỗi {interval}",
        "30 seconds": "30 giây",
        "1 minute": "1 phút",
        "5 minutes": "5 phút",
        "10 minutes": "10 phút",
        "15 minutes": "15 phút",
        "30 minutes": "30 phút",
        "1 hour": "1 giờ",
        "2 hours": "2 giờ",
        "4 hours": "4 giờ",
        "Shuffle": "Ngẫu nhiên",
        "Sequential": "Tuần tự",
        "Shuffle (Random)": "Xáo trộn (Ngẫu nhiên)",
        "Sequential (In Order)": "Tuần tự (Theo thứ tự)",
        "Open Dashboard": "Mở bảng điều khiển",
        "Next Wallpaper": "Hình nền tiếp theo",
        "Previous Wallpaper": "Hình nền trước",
        "Pause Shuffle": "Tạm dừng xáo trộn",
        "Resume Shuffle": "Tiếp tục xáo trộn",
        "Night Mode": "Chế độ ban đêm",
        " [Active]": " [Đang bật]",
        "All Screens": "Tất cả màn hình",
        "Interval": "Khoảng thời gian",
        "Mode": "Chế độ",
        "Open Wallpapers Folder": "Mở thư mục hình nền",
        "Reload Wallpapers": "Tải lại hình nền",
        "Exit": "Thoát",
        "Wallpaper: {title}": "Hình nền: {title}",
        "Status: {status} ({mode})": "Trạng thái: {status} ({mode})",
        "Current: {title}": "Hiện tại: {title}",
        "Wallpapers ({count})": "Hình nền ({count})",
        "Night Mode ({start} - {end})": "Chế độ ban đêm ({start} - {end})",
        "Target Screen: {screen}": "Màn hình đích: {screen}",
        "● Library: {count} wallpapers": "● Thư viện: {count} hình nền",
        "Type: {type}": "Loại: {type}",
        "Type: {type} • By {author}": "Loại: {type} • Tác giả: {author}",
        "🌙 Night Mode (Paused until {time})": "🌙 Ban đêm (Tạm dừng đến {time})",
        "● Active ({mode} • {interval})": "● Đang chạy ({mode} • {interval})",
        "Update available — {version} (click to open GitHub Releases)": "Có bản cập nhật — {version} (nhấn để mở GitHub Releases)",
        "Up to date — {version}": "Đang dùng phiên bản mới nhất — {version}",
    }
}


def supported_languages() -> tuple[str, ...]:
    return tuple(LANGUAGE_NAMES)


def normalize_language(language: str) -> str:
    return language if isinstance(language, str) and language in LANGUAGE_NAMES else "EN"


@lru_cache(maxsize=256)
def _template_pattern(template: str):
    parts = []
    for literal, field, _format_spec, _conversion in Formatter().parse(template):
        parts.append(re.escape(literal))
        if field is not None:
            parts.append(f"(?P<{field}>.*?)")
    return re.compile(r"\A" + "".join(parts) + r"\Z")


def translate_text(language: str, text: str) -> str:
    """Translate a source-English string, falling back to English if untranslated."""
    language = normalize_language(language)
    if language == "EN":
        return text

    catalog = TRANSLATIONS.get(language, {})
    translated = catalog.get(text)
    if translated is not None:
        return translated

    for template, localized_template in catalog.items():
        if "{" not in template:
            continue
        match = _template_pattern(template).fullmatch(text)
        if match:
            values = match.groupdict()
            for name in ("interval", "mode", "status", "type"):
                if name in values:
                    values[name] = translate_text(language, values[name])
            return localized_template.format(**values)
    return text
