/* فاطمة للاستشارات القانونية — سلوك الصفحة */
(function () {
  "use strict";

  var isEN = (document.documentElement.lang || "ar").toLowerCase().indexOf("en") === 0;
  var MSG = isEN
    ? {
        open: "Open menu",
        close: "Close menu",
        required: "Complete the required fields before sending.",
        phone: "That phone number does not look complete. Add the country code.",
        files: "Up to 5 files are accepted. Remove the extra ones and send again.",
        size: "Each file must be no larger than 5 MB.",
        label: "Request",
        ok: function (label) {
          return "Details checked: " + label + " is ready to send. This is a demo with no server connected, so nothing was sent now. On the final version the request reaches the office inbox and is answered.";
        }
      }
    : {
        open: "فتح القائمة",
        close: "إغلاق القائمة",
        required: "أكمل الحقول المطلوبة قبل الإرسال.",
        phone: "رقم الهاتف لا يبدو مكتملاً. أضف رمز الدولة.",
        files: "المستندات المقبولة حتى 5 ملفات. احذف ما زاد ثم أعد الإرسال.",
        size: "حجم الملف الواحد يجب ألا يزيد على 5 ميجابايت.",
        label: "الطلب",
        ok: function (label) {
          return "تم التحقق من البيانات: " + label + " جاهز للإرسال. هذه نسخة عرض بلا خادم متصل، لذلك لم يُرسل الطلب الآن. في النسخة النهائية يصل الطلب إلى بريد المكتب ويُردّ عليه.";
        }
      };

  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");

  /* قائمة الجوال */
  if (toggle && header && nav) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? MSG.close : MSG.open);
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        header.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", MSG.open);
      }
    });
    window.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && header.classList.contains("nav-open")) {
        header.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  /* السنة في الفوتر */
  var year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());


  /* زر واتساب: يفتح المحادثة برسالة جاهزة، ومعه ما عبّاه الزائر في نموذج الموعد */
  var fab = document.querySelector(".wa-fab");
  var appt = document.getElementById("appointment-form");
  if (fab && appt) {
    var waBase = fab.getAttribute("data-wa");
    var waGeneral = fab.getAttribute("data-msg") || "";
    var waDefault = fab.getAttribute("href");
    var fieldValue = function (id) {
      var el = document.getElementById(id);
      return el && el.value ? el.value.trim() : "";
    };
    var syncWa = function () {
      var name = fieldValue("a-name");
      var phone = fieldValue("a-phone");
      var service = fieldValue("a-service");
      var date = fieldValue("a-date");
      var time = fieldValue("a-time");
      var notes = fieldValue("a-notes");
      if (!name && !phone && !date && !notes) {
        fab.setAttribute("href", waDefault);
        return;
      }
      var lines = [isEN
        ? "Hello, I came from the Fatima for Legal Consultant website."
        : "السلام عليكم، وصلت إلى موقع فاطمة للاستشارات القانونية."];
      var add = function (label, v) { if (v) lines.push(label + ": " + v); };
      add(isEN ? "Name" : "الاسم", name);
      add(isEN ? "Phone" : "الهاتف", phone);
      add(isEN ? "Consultation type" : "نوع الاستشارة", service);
      add(isEN ? "Preferred date" : "التاريخ المفضل", date);
      add(isEN ? "Preferred time" : "الوقت المفضل", time);
      add(isEN ? "Notes" : "ملاحظات", notes);
      fab.setAttribute("href", waBase + "?text=" + encodeURIComponent(lines.join("\n")));
    };
    appt.addEventListener("input", syncWa);
    appt.addEventListener("change", syncWa);
  }

  /* النماذج — لا خادم في هذه النسخة */
  var forms = document.querySelectorAll("form.js-form, form#contact-form");

  Array.prototype.forEach.call(forms, function (form) {
    var status = form.querySelector(".form-status");
    var required = Array.prototype.slice.call(form.querySelectorAll("[required]"));
    var files = form.querySelector("input[type=file]");
    var label = form.getAttribute("data-demo") || MSG.label;

    function clearInvalid() {
      required.forEach(function (el) {
        el.classList.remove("invalid");
      });
      if (status) status.classList.remove("error");
    }

    required.forEach(function (el) {
      el.addEventListener("input", function () {
        el.classList.remove("invalid");
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      clearInvalid();

      var missing = required.filter(function (el) {
        return !el.value.trim();
      });
      if (missing.length) {
        missing.forEach(function (el) {
          el.classList.add("invalid");
        });
        if (status) {
          status.classList.add("error");
          status.textContent = MSG.required;
        }
        missing[0].focus();
        return;
      }

      var phone = form.querySelector("input[type=tel]");
      if (phone && phone.value.trim()) {
        var digits = phone.value.replace(/[^0-9]/g, "");
        if (digits.length < 7) {
          phone.classList.add("invalid");
          phone.focus();
          if (status) {
            status.classList.add("error");
            status.textContent = MSG.phone;
          }
          return;
        }
      }

      if (files && files.files && files.files.length) {
        if (files.files.length > 5) {
          if (status) {
            status.classList.add("error");
            status.textContent = MSG.files;
          }
          return;
        }
        var tooBig = Array.prototype.some.call(files.files, function (f) {
          return f.size > 5 * 1024 * 1024;
        });
        if (tooBig) {
          if (status) {
            status.classList.add("error");
            status.textContent = MSG.size;
          }
          return;
        }
      }

      if (status) {
        status.classList.remove("error");
        status.textContent = MSG.ok(label);
      }
      form.reset();
    });
  });
})();

/* ---------- v14: swipe rails (arrows on desktop, drag on mobile) ---------- */
(function () {
  var rails = document.querySelectorAll('[data-rail]');
  Array.prototype.forEach.call(rails, function (wrap) {
    var rail = wrap.querySelector('.rail');
    var prev = wrap.querySelector('.rail-prev');
    var next = wrap.querySelector('.rail-next');
    if (!rail || !prev || !next) return;

    function step() {
      var card = rail.querySelector('figure');
      if (!card) return 300;
      var gap = parseFloat(getComputedStyle(rail).columnGap || '16') || 16;
      return card.getBoundingClientRect().width + gap;
    }
    function rtl() {
      return getComputedStyle(rail).direction === 'rtl';
    }
    function update() {
      var max = rail.scrollWidth - rail.clientWidth - 2;
      var pos = Math.abs(rail.scrollLeft);
      prev.disabled = pos <= 2;
      next.disabled = pos >= max;
    }
    prev.addEventListener('click', function () {
      rail.scrollBy({ left: (rtl() ? 1 : -1) * step(), behavior: 'smooth' });
    });
    next.addEventListener('click', function () {
      rail.scrollBy({ left: (rtl() ? -1 : 1) * step(), behavior: 'smooth' });
    });
    rail.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });
})();
