"""Checks, decision and letters. No model here: `solve` gets it as the `ask` function."""
import json, re, unicodedata
from pathlib import Path

SCHEMA = json.loads((Path(__file__).parent / "schema.json").read_text(encoding="utf-8"))
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
EMPTY_BRIEF = {"asks": "", "change": "", "conditions": [], "keep": [], "sections": [], "insert_en": ""}
MUST_BE_EMPTY = {"change": ["offer", "options"], "refuse": ["options"], "ask": ["offer", "brief"],
                 "answer": ["offer", "options", "brief"],
                 "note": ["task_quote", "say", "offer", "options", "brief"]}
LABELS = {"revise": "Доопрацювати", "decline_change": "Не змінювати, є спірне", "clarify": "Уточнити",
          "closed_approved": "Погоджено", "closed_declined": "Відхилено", "answer_only": "Відповісти"}
EFFECTS = {"none": "без змін", "weakens": "слабша", "removes": "зникає"}
PHRASES = {
    "uk": {"about": "У вашому листі: «{}»", "doing": "Просимо Хірона змінити:", "offer": "Можна так: {}", "where": "У завданні: «{}»", "option": "- Якщо «{}»: {}",
           "closed_approved": "Беремо завдання як є.", "closed_declined": "Добре, це завдання не беремо.",
           "noted": " Взяли до відома: {}.", "empty": "Чи берете завдання як є, чи щось змінити?"},
    "en": {"about": "In your message: “{}”", "doing": "We are asking Chiron to change:", "offer": "This would work: {}", "where": "In the assignment: “{}”", "option": "- If “{}”: {}",
           "closed_approved": "We take the assignment as it is.", "closed_declined": "Understood, we drop this assignment.",
           "noted": " Noted: {}.", "empty": "Do you take the assignment as it is, or should something change?"}}


# ---------- text ----------

def norm(text):
    """Ignore line breaks, quote marks, apostrophes, dashes, case and Markdown when looking for a quote."""
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"[*_#`>|\\'\"’‘ʼ′“”„«»​﻿]", "", text)
    return re.sub(r"\s+", " ", re.sub(r"[‐‑–—−]", "-", text)).strip(" .,;:").casefold()


def own_words(feedback):
    """Feedback without the `>` lines quoted from earlier mail."""
    return "\n".join("¶" if line.lstrip().startswith(">") else line for line in feedback.splitlines())


def has_quote(quote, text):
    return bool(norm(quote)) and norm(quote) in norm(text)


def words(text):
    return len(text.split())


def language(text):
    """`uk` or `en` by the share of Cyrillic; up to 5 words is `uk`."""
    letters = re.findall(r"[^\W\d_]", text)
    cyrillic = sum("Ѐ" <= c <= "ӿ" for c in letters)
    return "uk" if words(text) <= 5 or cyrillic >= 0.3 * len(letters) else "en"


def foreign_part(feedback, case_id):
    """Paragraphs of a shared letter that start with another assignment's number (Latin or Cyrillic A)."""
    own, out, foreign = re.search(r"[AА](\d+)$", case_id), [], False
    for line in feedback.splitlines() if own else []:
        start = re.match(r"[\s*_#-]*[AА](\d+)\b", line)
        if start:
            foreign = int(start[1]) != int(own[1])
        elif not line.strip():
            foreign = False
        if foreign:
            out.append(line)
    return "\n".join(out)


def cut_emails(value, sources, cut):
    """Remove addresses absent from the input files; `cut` collects them."""
    if isinstance(value, dict):
        return {k: cut_emails(v, sources, cut) for k, v in value.items()}
    if isinstance(value, list):
        return [cut_emails(v, sources, cut) for v in value]
    if not isinstance(value, str):
        return value

    def replace(m):
        if m[0].casefold() in sources.casefold():
            return m[0]
        cut.append(m[0])
        return "[пошту вирізано]"
    return EMAIL.sub(replace, value)


# ---------- checks (section 6) ----------

def schema_errors(value, schema=SCHEMA, path="відповідь"):
    """The small part of JSON Schema that schema.json uses."""
    kind = {"object": dict, "array": list, "string": str, "boolean": bool}[schema["type"]]
    if not isinstance(value, kind):
        return [f"{path}: очікували {schema['type']}"]
    if "enum" in schema and value not in schema["enum"]:
        return [f"{path}: недозволене значення {value!r}"]
    if kind is dict:
        if set(value) != set(schema["properties"]):
            return [f"{path}: не той набір полів"]
        return [e for k, sub in schema["properties"].items() for e in schema_errors(value[k], sub, f"{path}.{k}")]
    if kind is list:
        return [e for i, v in enumerate(value, 1) for e in schema_errors(v, schema["items"], f"{path}[{i}]")]
    return []


def drop_extra(answer):
    """Empty the fields that the action must not have; return what was dropped."""
    dropped = []
    for i, it in enumerate(answer["items"], 1):
        for field in MUST_BE_EMPTY[it["action"]]:
            blank = EMPTY_BRIEF if field == "brief" else [] if field == "options" else ""
            if it[field] != blank:
                it[field] = blank
                dropped.append(f"пункт {i} ({it['action']}): відкинуто зайве поле {field}")
    return dropped


def formal_errors(answer, assignment, feedback):
    """Errors worth one retry: quotes, required fields, language."""
    errors, said = [], own_words(feedback)
    lang = language(said)
    if answer["stance"] != "none" and not answer["stance_quote"].strip():
        errors.append("stance без stance_quote")
    if answer["stance_quote"].strip() and not has_quote(answer["stance_quote"], said):
        errors.append(f"stance_quote не дослівна: «{answer['stance_quote']}»")
    for i, it in enumerate(answer["items"], 1):
        action, brief, bad = it["action"], it["brief"], []
        if not has_quote(it["quote"], said):
            bad.append(f"quote не дослівна або не зі слів викладача: «{it['quote']}»")
        if it["task_quote"].strip() and not has_quote(it["task_quote"], assignment):
            bad.append(f"task_quote не дослівна: «{it['task_quote']}»")
        if not it["task_quote"].strip() and (action in ("change", "refuse") or action == "answer" and it["covered"] == "full"):
            bad.append("немає task_quote")
        if action != "note" and not it["say"].strip():
            bad.append("немає say")
        if action == "change" or action == "refuse" and it["offer"].strip():
            if not brief["change"].strip() or not any(k.strip() for k in brief["keep"]):
                bad.append("у brief мають бути change і keep")
        if action == "ask" and len({norm(o["then"]) for o in it["options"]} - {""}) < 2:
            bad.append("потрібно щонайменше 2 options з різними then")
        texts = [(t, lang) for t in (it["say"], it["offer"], *(s for o in it["options"] for s in o.values()))]
        texts += [(t, "uk") for t in (brief["asks"], brief["change"], *brief["conditions"], *brief["keep"])]
        for text, want in texts + [(brief["insert_en"], "en")]:
            if words(text) > 5 and language(text) != want:
                bad.append(f"має бути мовою {want}: «{text[:60]}»")
        errors += [f"пункт {i} ({action}): {b}" for b in bad]
    return errors


def contradictions(answer):
    """Logical conflicts: shown to a human at once, never retried."""
    out = []
    for i, it in enumerate(answer["items"], 1):
        action, effect = it["action"], it["effect"]
        if action == "change" and effect == "removes":
            out.append(f"пункт {i}: правка прибирає те, що має лишитися")
        if action == "change" and it["covered"] == "full":
            out.append(f"пункт {i}: правка того, що вже є в завданні")
        if action == "refuse" and effect != "removes":
            out.append(f"пункт {i}: спірне, але нічого не втрачається")
        if action == "change" and not it["share"]:
            out.append(f"пункт {i}: правка не для показу Хірону, її не передано")
        if answer["stance"] == "declined" and action != "note":
            out.append(f"пункт {i}: завдання відхилено, але є окреме прохання; вирішує людина")
    return out


def numbers(text):
    return {n.replace(",", ".") for n in re.findall(r"\d+(?:[.,:]\d+)*", text)}


def soft_warnings(answer, sources, feedback, case_id, letter_words, comment_words):
    out, foreign = [], foreign_part(feedback, case_id)
    if letter_words > 250:
        out.append(f"лист викладачу: {letter_words} слів, межа 250")
    if comment_words > 300:
        out.append(f"коментар Хірону: {comment_words} слів, межа 300")
    for i, it in enumerate(answer["items"], 1):
        if it["action"] == "ask" and words(it["say"]) > 40:
            out.append(f"пункт {i}: питання довше за 40 слів")
        if it["action"] == "refuse" and not it["offer"].strip():
            out.append(f"пункт {i}: немає прийнятного варіанта")
        if has_quote(it["quote"], foreign):
            out.append(f"пункт {i}: цитата з частини про інше завдання")
        brief = {k: v for k, v in (it["brief"] or {}).items() if k != "insert_en"}  # its numbers are marked illustrative
        text = json.dumps([it["say"], it["offer"], it["options"], brief], ensure_ascii=False)
        unknown = numbers(text) - numbers(sources)
        if unknown:
            out.append(f"пункт {i}: числа не з джерел: {', '.join(sorted(unknown))}")
    return out


# ---------- decision (section 5) ----------

def decide(stance, actions):
    if stance == "declined":
        return "closed_declined"
    for action, decision in (("change", "revise"), ("refuse", "decline_change"), ("ask", "clarify")):
        if action in actions:
            return decision
    if stance == "approved":
        return "closed_approved"
    return "answer_only" if "answer" in actions else "clarify"


# ---------- letters ----------

def merged(lists):
    return list(dict.fromkeys(s.strip() for one in lists for s in one if s.strip()))


def chiron_comment(case_id, items, with_insert=True):
    """Comment for Chiron, only from the items that may be shared; empty without changes."""
    shared = [it for it in items if it["share"]]
    changes = [it for it in shared if it["action"] == "change"]
    if not changes:
        return ""
    out = [f"Завдання {case_id}. Внесіть лише ці правки, решту не змінюйте."]
    for n, it in enumerate(changes, 1):
        b = it["brief"]
        out.append(f"**Правка {n}.** Викладач просить: {b['asks'].strip() or '«' + it['quote'] + '»'}")
        out.append(f"Що змінити: {b['change']}")
        if b["sections"]:
            out.append("Де: " + "; ".join(b["sections"]))
        if b["insert_en"].strip() and with_insert:
            out.append("Вставка англійською:\n\n" + "\n".join("> " + s for s in b["insert_en"].strip().splitlines()))
    for title, lines in (("Умови", merged(it["brief"]["conditions"] for it in changes)),
                         ("Зберегти", merged(it["brief"]["keep"] for it in changes)),
                         ("Ще не вирішено, не змінювати", [f"«{it['quote']}»" for it in shared if it["action"] in ("refuse", "ask")])):
        if lines:
            out.append(f"**{title}:**\n\n" + "\n".join("- " + s for s in lines))
    return "\n\n".join(out)


def teacher_parts(decision, items, lang, stance_quote=""):
    """(disputed, reply): what needs the teacher's decision, and answers or the closing line."""
    p, disputed, reply = PHRASES[lang], [], []
    if decision.startswith("closed_"):
        notes = [f"«{it['quote'].strip(' .')}»" for it in items if it["action"] == "note" and it["share"]
                 and norm(it["quote"]) not in norm(stance_quote)]
        reply.append(p[decision] + (p["noted"].format("; ".join(notes)) if notes else ""))
    if decision == "closed_declined":
        return "", reply[0]
    for it in items:
        block = [p["about"].format(it["quote"]), it["say"]]
        if it["action"] in ("refuse", "answer") and it["task_quote"].strip():
            block.append(p["where"].format(it["task_quote"]))
        if it["action"] == "refuse" and it["offer"].strip():
            block.append(p["offer"].format(it["offer"]))
        if it["action"] == "ask":
            block.append("\n".join(p["option"].format(o["answer"], o["then"]) for o in it["options"]))
        if it["action"] in ("refuse", "ask"):
            disputed.append("\n\n".join(block))
        if it["action"] == "answer":
            reply.append("\n\n".join(block))
    doing = ["- " + it["say"] for it in items if it["action"] == "change" and it["share"]]
    if doing:
        reply.append(p["doing"] + "\n\n" + "\n".join(doing))
    if decision == "clarify" and not disputed:
        disputed.append(p["empty"])
    return "\n\n".join(disputed), "\n\n".join(reply)


def plural(n, one, few, many):
    form = one if n % 10 == 1 and n % 100 != 11 else few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many
    return f"{n} {form}"


def headline(decision, items):
    def count(action, *forms, share=(True, False)):
        n = sum(it["action"] == action and it["share"] in share for it in items)
        return [plural(n, *forms)] if n else []
    if decision == "closed_declined":
        left = sum(it["action"] != "note" for it in items)
        parts = [plural(left, "прохання", "прохання", "прохань") + " вирішує людина"] if left else []
    else:
        parts = (count("change", "правка Хірону", "правки Хірону", "правок Хірону", share=(True,))
                 + count("change", "правка не передана", "правки не передані", "правок не передано", share=(False,))
                 + count("refuse", "спірне вам", "спірні вам", "спірних вам")
                 + count("ask", "питання вам", "питання вам", "питань вам")
                 + count("answer", "відповідь вам", "відповіді вам", "відповідей вам"))
    return " · ".join([LABELS[decision]] + ([", ".join(parts)] if parts else []))


def to_markdown(r):
    answer, items = r["answer"], r["answer"]["items"]
    out = [f"# {r['id']} · {r['headline']}"]
    if r["check_me"]:
        out.append("**Перевірте самі:**\n\n" + "\n".join("- " + s for s in r["check_me"]))
    out += ["## Можна зробити зараз", r["chiron_comment"] or "Поки передавати нічого."]
    if r["chiron_comment"]:
        effects = [EFFECTS[it["effect"]] for it in items if it["action"] == "change" and it["share"]]
        out.append("Нова перевірка: " + "; ".join(f"правка {n}: {e}" for n, e in enumerate(effects, 1)))
    out += ["## Спірне", r["disputed"] or "Спірного немає."]
    if r["reply"]:
        out += ["## Відповідь викладачу", r["reply"]]
    notes = [f"- «{it['quote']}»" for it in items if it["action"] == "note"]
    if notes:
        out += ["## Взяли до відома", "\n".join(notes)]
    grounds = [f"- Позиція щодо завдання (`{answer['stance']}`): «{answer['stance_quote']}»"] if answer["stance_quote"] else []
    for it in items:
        if it["action"] != "note":
            grounds.append(f"- «{it['quote']}» → `{it['action']}`; вже є: `{it['covered']}`; перевірка: {EFFECTS[it['effect']]}"
                           + (f"\n  - У завданні: «{it['task_quote']}»" if it["task_quote"] else ""))
    if grounds:
        out += ["## Підстави", "\n".join(grounds)]
    if r["warnings"]:
        out += ["## Попередження", "\n".join("- " + s for s in r["warnings"])]
    return "\n\n".join(out) + "\n"


# ---------- the whole path ----------

def find_id(assignment):
    """Part of the first heading before `·`; `case` without a heading."""
    m = re.search(r"^#+[ \t]+([^·\n]+)", assignment, re.M)
    return m[1].strip() if m else "case"


def solve(assignment, feedback, case_id, principles, ask):
    """`ask(message) -> answer` is the model; it is called once, or twice after a formal error."""
    case_id = case_id or find_id(assignment)
    lang = language(own_words(feedback))
    message = (f"<chiron_principles>\n{principles}\n</chiron_principles>\n\n<current_id>{case_id}</current_id>\n"
               f"<teacher_language>{'українська' if lang == 'uk' else 'English'}</teacher_language>\n\n"
               f"<assignment>\n{assignment}\n</assignment>\n\n<feedback>\n{feedback}\n</feedback>")
    cut, attempts, check_me = [], [], []

    def attempt(text):
        raw = cut_emails(ask(text), assignment + feedback, cut)
        attempts.append(raw)
        errors = schema_errors(raw)
        if errors:
            return None, errors, []
        answer = json.loads(json.dumps(raw))
        dropped = drop_extra(answer)
        return answer, formal_errors(answer, assignment, feedback), dropped

    answer, errors, dropped = attempt(message)
    first_errors = errors
    if errors:
        first = answer
        answer, errors, dropped = attempt(
            f"{message}\n\n<previous_answer>\n{json.dumps(attempts[0], ensure_ascii=False)}\n</previous_answer>\n\n"
            "Код знайшов у попередній відповіді формальні помилки. Виправ лише їх, дії та кількість пунктів не змінюй:\n- "
            + "\n- ".join(errors))
        check_me += ["після повтору лишилося: " + e for e in errors]
        if first and answer and [(i["action"], i["effect"]) for i in first["items"]] != [(i["action"], i["effect"]) for i in answer["items"]]:
            check_me.append("повтор змінив дії, наслідки або кількість пунктів; збережено обидві спроби")
        answer = answer or first or {"stance": "none", "stance_quote": "", "items": []}

    items = answer["items"]
    decision = decide(answer["stance"], {it["action"] for it in items})
    check_me += contradictions(answer)
    if decision == "clarify" and not any(it["action"] == "ask" for it in items):
        check_me.append("у відгуку не знайдено ні прохань, ні позиції")
    if cut:
        check_me.append("вирізано пошту, якої немає у вхідних файлах")
    declined = decision == "closed_declined"
    comment = "" if declined else chiron_comment(case_id, items)
    disputed, reply = teacher_parts(decision, items, lang, answer["stance_quote"])
    letter = "\n\n".join(filter(None, (disputed, reply)))
    comment_words = 0 if declined else words(chiron_comment(case_id, items, with_insert=False))
    warnings = dropped + soft_warnings(answer, assignment + feedback + principles, feedback, case_id, words(letter), comment_words)
    return {"id": case_id, "decision": decision, "headline": headline(decision, items), "check_me": check_me,
            "chiron_comment": comment, "teacher_letter": letter, "disputed": disputed, "reply": reply,
            "warnings": warnings, "answer": answer,
            "retry": {"errors": first_errors, "attempts": attempts} if first_errors else None}
