function formatTime(date, timeZone) {
    return new Intl.DateTimeFormat(undefined, {
        hour: "numeric",
        minute: "2-digit",
        second: "2-digit",
        timeZone: timeZone
    }).format(date);
}

function formatDate(date, timeZone) {
    return new Intl.DateTimeFormat(undefined, {
        weekday: "short",
        month: "short",
        day: "numeric",
        year: "numeric",
        timeZone: timeZone
    }).format(date);
}

function updateClock() {
    const now = new Date();
    const localTimeElement = document.getElementById("local-time");
    const localDateElement = document.getElementById("local-date");
    const canberraTimeElement = document.getElementById("canberra-time");
    const canberraDateElement = document.getElementById("canberra-date");

    if (!localTimeElement || !localDateElement || !canberraTimeElement || !canberraDateElement) {
        return;
    }

    localTimeElement.textContent = formatTime(now);
    localDateElement.textContent = formatDate(now);
    localTimeElement.dateTime = now.toISOString();

    canberraTimeElement.textContent = formatTime(now, "Australia/Sydney");
    canberraDateElement.textContent = formatDate(now, "Australia/Sydney");
    canberraTimeElement.dateTime = now.toISOString();
}

updateClock();
setInterval(updateClock, 1000);
