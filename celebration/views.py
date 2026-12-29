import os
from datetime import date, datetime
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Memory, LoveNote
from .forms import BirthdayEntryForm, MemoryUploadForm, LoveNoteForm


def get_hinglish_defaults(bf_name="Tarun"):
    display_name = bf_name if bf_name and bf_name.lower() not in ['akuu', 'my love'] else "Tarun (Pandit Ji)"
    title = f"Happy Birthday Mere Pandit Ji ({display_name}) ❤️"
    message = (
        f"Mere pyare {display_name},\n\n"
        "Happy Birthday to the most special person in my life! ❤️🎂\n\n"
        "Sach bataun to jab se tum meri zindagi me aaye ho na, sab kuch kitna khubsurat aur pyara ho gaya hai. "
        "Tumhara wo bina wajah mujhe hasana, meri chhoti-chhoti baaton ka itna khayal rakhna, aur jab bhi main pareshan hoti hoon "
        "to bas tumhara ek baar pyar se kehna ki 'chinta mat karo, main hoon na'... ye mere liye duniya ka sabse bada sukoon hai.\n\n"
        "Tum sirf mere boyfriend nahi ho, mere sabse ache dost, mera sukoon aur meri safe place ho. "
        "Aaj tumhare birthday par main rab se bas yahi dua karti hoon ki tum hamesha khush raho, hamesha aise hi muskurate raho, "
        "aur tumhe duniya ki saari khushiyan, success aur mera dher saara pyar mile!\n\n"
        "I love you so so much Pandit Ji, hamesha aur hamesha ke liye! ❤️✨"
    )
    reasons = (
        "Tumhari pyari si smile jo mera pura din bana deti hai 💖\n"
        "Jab tum mujhe 'meri jaan' bolkar pamper karte ho 🥰\n"
        "Tumhare sath ghanto baatein karna aur waqt ka pata na chalna ⏳\n"
        "Har mushkil me bina kuch bole mera hath tham kar khade rehna 🤝\n"
        "Tumhari wo bacho jaisi masoomiyat aur pyari shararatein ✨\n"
        "Mujhe duniya me sabse jyada special feel karwana 👑\n"
        "Mera itna dhyaan rakhna aur bina bole meri baatein samajh jana ❤️"
    )
    signature = "Hamesha sirf aur sirf tumhari (Akuu), With endless love ❤️"
    return title, message, reasons, signature


def ensure_default_love_note(bf_name="Tarun"):
    """Ensure love note exists in authentic emotional Hinglish."""
    title, message, reasons, signature = get_hinglish_defaults(bf_name)
    note, created = LoveNote.objects.get_or_create(
        id=1,
        defaults={
            'title': title,
            'message': message,
            'special_reasons': reasons,
            'signature': signature
        }
    )
    if not created and "From the moment you came" in note.message:
        note.title = title
        note.message = message
        note.special_reasons = reasons
        note.signature = signature
        note.save()
    return note


def check_is_akuu(request):
    """Check if current active user is Akuu (editor) or Tarun (viewer)."""
    user_role = request.session.get('user_role', 'tarun').lower()
    user_name = request.session.get('user_name', '').strip().lower()
    if user_role == 'akuu' or user_name in ['akuu', 'akansha', 'akanksha']:
        return True
    return False


def landing_view(request):
    """Landing view to enter Name, Role, and Date of Birth."""
    if request.method == 'POST':
        form = BirthdayEntryForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name'].strip()
            role = form.cleaned_data.get('user_role', 'tarun')
            dob = form.cleaned_data['dob']

            # Auto-detect if name is Akuu
            if name.lower() in ['akuu', 'akansha', 'akanksha']:
                role = 'akuu'

            request.session['user_role'] = role
            request.session['user_name'] = name
            request.session['bf_name'] = 'Tarun' if role == 'akuu' else name
            request.session['bf_dob'] = dob.isoformat()

            ensure_default_love_note(request.session['bf_name'])
            return redirect('celebration')
    else:
        initial = {
            'name': request.session.get('user_name', 'Tarun'),
            'user_role': request.session.get('user_role', 'tarun'),
            'dob': request.session.get('bf_dob', '1999-10-15')
        }
        form = BirthdayEntryForm(initial=initial)

    return render(request, 'celebration/landing.html', {'form': form})


def celebration_view(request):
    """Main celebratory birthday view with cake, confetti, and countdown/age."""
    bf_name = request.session.get('bf_name', 'Tarun')
    dob_str = request.session.get('bf_dob', '1999-10-15')
    is_akuu = check_is_akuu(request)

    try:
        dob = datetime.strptime(dob_str, '%Y-%m-%d').date()
        today = date.today()

        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        is_birthday_today = (today.month == dob.month and today.day == dob.day)

        next_bday = date(today.year, dob.month, dob.day)
        if next_bday < today:
            next_bday = date(today.year + 1, dob.month, dob.day)
        days_until_bday = (next_bday - today).days
        days_on_earth = (today - dob).days

    except Exception:
        age = 25
        is_birthday_today = True
        days_until_bday = 0
        days_on_earth = 9125

    context = {
        'bf_name': bf_name,
        'user_name': request.session.get('user_name', 'Tarun'),
        'bf_dob': dob_str,
        'age': age,
        'is_birthday_today': is_birthday_today,
        'days_until_bday': days_until_bday,
        'days_on_earth': days_on_earth,
        'is_akuu': is_akuu,
    }
    return render(request, 'celebration/celebration.html', context)


def love_note_view(request):
    """Special romantic love note view."""
    bf_name = request.session.get('bf_name', 'Tarun')
    is_akuu = check_is_akuu(request)
    note = ensure_default_love_note(bf_name)

    edit_mode = request.GET.get('edit') == '1'
    if request.method == 'POST':
        # Permission check: Only Akuu can edit love note!
        if not is_akuu:
            messages.error(request, "Sirf Akuu hi love letter edit kar sakti hain! Tarun ke liye ye sirf padhne aur mehsoos karne ke liye hai ❤️")
            return redirect('love_note')

        form = LoveNoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, "Aapka pyara sa love note update ho gaya hai! 💌")
            return redirect('love_note')
    else:
        form = LoveNoteForm(instance=note)

    context = {
        'bf_name': bf_name,
        'user_name': request.session.get('user_name', 'Tarun'),
        'note': note,
        'reasons': note.get_reasons_list(),
        'form': form,
        'edit_mode': edit_mode,
        'is_akuu': is_akuu,
    }
    return render(request, 'celebration/love_note.html', context)


def memories_view(request):
    """Memories scrapbook and photo gallery view."""
    bf_name = request.session.get('bf_name', 'Tarun')
    is_akuu = check_is_akuu(request)
    memories = Memory.objects.all()

    if request.method == 'POST':
        # Permission check: Only Akuu can add photos!
        if not is_akuu:
            messages.error(request, "Sirf Akuu hi photos add kar sakti hain! Tarun ke liye ye sirf dekhne ke liye hai ❤️")
            return redirect('memories')

        form = MemoryUploadForm(request.POST, request.FILES)
        if form.is_valid():
            memory = form.save(commit=False)
            if not memory.title:
                memory.title = f"Best Moment with {bf_name} 💕"
            if not memory.caption:
                memory.caption = f"Hamara sabse pyara aur yaadgaar pal, jo hamesha mere dil ke kareeb rahega! ❤️✨"
            if not memory.date_taken:
                memory.date_taken = date.today()
            memory.save()
            messages.success(request, f"Photo successfully add ho gayi! 'Best Moment with {bf_name}' scrapbook me save ho gaya hai 📸✨")
            return redirect('memories')
        else:
            messages.error(request, "Photo upload karne me error aayi. Kripya image file (.jpg, .png) select karein.")
    else:
        form = MemoryUploadForm(initial={
            'title': f'Best Moment with {bf_name}',
            'caption': f'A very special memory with {bf_name} ❤️',
            'date_taken': date.today().isoformat()
        })

    context = {
        'bf_name': bf_name,
        'user_name': request.session.get('user_name', 'Tarun'),
        'memories': memories,
        'form': form,
        'is_akuu': is_akuu,
    }
    return render(request, 'celebration/memories.html', context)


def delete_memory_view(request, pk):
    """Delete a memory item (Only Akuu can delete)."""
    if request.method == 'POST':
        if not check_is_akuu(request):
            messages.error(request, "Sirf Akuu hi memories delete kar sakti hain!")
            return redirect('memories')
        memory = get_object_or_404(Memory, pk=pk)
        memory.delete()
        messages.info(request, "Memory hata di gayi hai.")
    return redirect('memories')


def switch_role_view(request):
    """Easily switch between Tarun (Viewer) and Akuu (Editor) mode."""
    target_role = request.GET.get('role', 'tarun').lower()
    if target_role == 'akuu':
        request.session['user_role'] = 'akuu'
        request.session['user_name'] = 'Akuu'
        messages.success(request, "🌸 Switched to Akuu Mode! Ab aap photos upload aur love note edit kar sakti hain.")
    else:
        request.session['user_role'] = 'tarun'
        request.session['user_name'] = 'Tarun'
        messages.info(request, "🎂 Switched to Tarun Mode! Ab ye Birthday Boy view me hai (Sirf dekhne aur songs sunne ke liye).")
    
    referrer = request.META.get('HTTP_REFERER')
    return redirect(referrer if referrer else 'celebration')


def upload_audio_view(request):
    """Allow Akuu to upload local MP3 for Happy Birthday Pandit Ji or Agar Tum Saath Ho."""
    if not check_is_akuu(request):
        messages.error(request, "Sirf Akuu hi songs upload kar sakti hain!")
        return redirect('celebration')

    if request.method == 'POST' and request.FILES.get('audio_file'):
        audio_file = request.FILES['audio_file']
        song_key = request.POST.get('song_key', 'agartum')
        filename = 'happy_birthday_pandit_ji.mp3' if song_key == 'panditji' else 'agar_tum_saath_ho.mp3'
        
        target_dir = settings.BASE_DIR / 'celebration' / 'static' / 'celebration' / 'audio'
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / filename
        
        with open(target_path, 'wb+') as dest:
            for chunk in audio_file.chunks():
                dest.write(chunk)
                
        messages.success(request, f"Song '{filename}' successfully upload ho gaya! Ab ye real voice me play hoga 🎶✨")

    referrer = request.META.get('HTTP_REFERER')
    return redirect(referrer if referrer else 'celebration')


def reset_session_view(request):
    """Clear session data to restart flow."""
    request.session.flush()
    return redirect('landing')
