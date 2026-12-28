<?php
// CNP website enquiry form: checks the form and emails it to office@cnpesl.com.
// Answers JSON to the page's script, or redirects when JavaScript is off.
declare(strict_types=1);

const TO = 'office@cnpesl.com';
const FROM = 'office@cnpesl.com';
const SERVICES = [
    'structural-design' => 'Structural design',
    'structural-integrity-assessment' => 'Structural integrity and forensic assessment',
    'ndt-testing' => 'Non-destructive testing (NDT)',
    'construction-supervision' => 'Project management and construction supervision',
    'other' => 'Something else',
    '' => 'Not stated',
];
const LIMIT_PER_HOUR = 5;

if (!function_exists('mb_substr')) {
    function mb_substr(string $s, int $start, ?int $len = null): string { return substr($s, $start, $len); }
    function mb_strlen(string $s): int { return strlen($s); }
}

$wantsJson = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');

function finish(bool $ok, string $code, bool $json): never
{
    if ($json) {
        http_response_code($ok ? 200 : ($code === 'invalid' ? 422 : 500));
        header('Content-Type: application/json; charset=utf-8');
        header('Cache-Control: no-store');
        echo json_encode(['ok' => $ok, 'code' => $code]);
    } else {
        header('Location: ' . ($ok ? '/enquiry-sent.html' : '/contact.html?enquiry=' . $code . '#enquiry'), true, 303);
    }
    exit;
}

function field(string $key, int $max, bool $oneLine = true): string
{
    $v = $_POST[$key] ?? '';
    if (!is_string($v)) return '';
    $v = trim($v);
    if ($oneLine) $v = preg_replace('/[\r\n\t]+/', ' ', $v) ?? '';
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr($v, 0, $max);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: /contact.html#enquiry', true, 303);
    exit;
}

// Only accept posts from our own pages.
$from = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($from !== '' && !preg_match('#^https?://(www\.)?cnpesl\.com(?::\d+)?(/|$)#i', $from)) finish(false, 'invalid', $wantsJson);

// Spam: honeypot filled, or sent faster than a person could type. Pretend it worked.
$elapsed = $_POST['elapsed'] ?? '';
if (field('hp_field', 200) !== '' || (is_string($elapsed) && ctype_digit($elapsed) && (int)$elapsed < 3000)) {
    finish(true, 'sent', $wantsJson);
}

$name = field('name', 100);
$company = field('company', 150);
$email = field('email', 200);
$phone = field('phone', 40);
$service = field('service', 60);
$message = field('message', 5000, false);

if (mb_strlen($name) < 2 || !filter_var($email, FILTER_VALIDATE_EMAIL) || mb_strlen($message) < 10
    || !array_key_exists($service, SERVICES) || ($phone !== '' && !preg_match('/^[0-9 +().\-\/]{5,40}$/', $phone))) {
    finish(false, 'invalid', $wantsJson);
}

// Simple limit per visitor, kept outside the web root.
$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$store = dirname(__DIR__) . '/.enquiry-limit.json';
$fh = @fopen($store, 'c+');
if ($fh && flock($fh, LOCK_EX)) {
    $seen = json_decode((string)stream_get_contents($fh), true) ?: [];
    $now = time();
    foreach ($seen as $k => $times) {
        $seen[$k] = array_values(array_filter((array)$times, fn($t) => $t > $now - 3600));
        if (!$seen[$k]) unset($seen[$k]);
    }
    $key = hash('sha256', $ip);
    if (count($seen[$key] ?? []) >= LIMIT_PER_HOUR) {
        flock($fh, LOCK_UN);
        fclose($fh);
        finish(false, 'limit', $wantsJson);
    }
    $seen[$key][] = $now;
    ftruncate($fh, 0);
    rewind($fh);
    fwrite($fh, json_encode($seen));
    flock($fh, LOCK_UN);
    fclose($fh);
}

date_default_timezone_set('Africa/Lagos');
$label = SERVICES[$service];
$subject = 'Website enquiry: ' . ($service === '' ? 'general' : $label) . ' from ' . $name;
$body = "New enquiry from the contact form on cnpesl.com\n\n"
    . "Name:     $name\n"
    . 'Company:  ' . ($company ?: '-') . "\n"
    . "Email:    $email\n"
    . 'Phone:    ' . ($phone ?: '-') . "\n"
    . "Service:  $label\n\n"
    . "Message:\n" . wordwrap(str_replace("\r\n", "\n", $message), 76, "\n", true) . "\n\n"
    . '--' . "\nSent " . date('j M Y, H:i') . " (Lagos time) from IP $ip.\nReply to this email to answer $name directly.\n";

$headers = [
    'From' => 'CNP Website <' . FROM . '>',
    'Reply-To' => $email,
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding' => '8bit',
    'X-Mailer' => 'cnpesl.com enquiry form',
];

$sent = mail(TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . FROM);
finish($sent, $sent ? 'sent' : 'failed', $wantsJson);
