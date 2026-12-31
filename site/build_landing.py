# 과목 전용 랜딩페이지 → dist/<slug>/index.html (보컬 2026-12-14 원장님 지시서, 기타 2026-12-14 "보컬처럼")
# build.py 맨 마지막(build_home.py 다음)에 exec로 실행된다. build_subjects.py가 만든 같은 주소의 짧은 과목 페이지를 덮어쓴다.
# 과목마다 LANDINGS 설정 하나. 문구는 확인된 사실 + 원장님이 준 문구만 (CLAUDE.md 3번). 사진은 WebP로 dist/img/<prefix>-*.webp.
# llms.txt에도 과목별 요약을 붙인다.

_AR = json.load(open(os.path.join(HERE, 'data/results_archive.json'), encoding='utf-8'))
BOOK = C.get('naverPlace') or C['naverMap']
EXAM_LINE = '시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.'  # 원장님 승인 문구 (CLAUDE.md 1번)
EXAM_MORE = '<p class="v-more"><a href="../admission/">입시 과정 보기 →</a><a href="../results/">합격자 명단 →</a></p>'
WHY_COMMON = [('1:1 PERSONAL LESSON', '모든 수업은 한 사람의 목표와 실력에 맞춰 1:1로 진행합니다.'),
              None,  # 과목별 강사진 문장
              ('PRACTICE ENVIRONMENT', '학원 안 연습실 25개, 수강생은 매일 1시간 무료. 이와 별도로 프리미엄 개인 연습실 4곳과 녹음 스튜디오 THE ENOCH STUDIO를 따로 운영합니다.'),
              ('MUSIC EDUCATION SYSTEM', '1:1 레슨과 함께 합주 · 화성학 · 미디작곡 단체 수업을 이어서 들을 수 있어요.')]
FAQ_LATE = ('입시 준비를 늦게 시작해도 괜찮을까요?', '늦게 시작해도 괜찮습니다. 한 사람에게 맞춘 1:1 수업이라, 지금 시작하는 자리에서 그 사람이 낼 수 있는 최대치를 끌어올리도록 함께 노력해요.')  # 2026-12-14 원장님
FAQ_COMMON = [
    ('앨범 작업이나 보컬 녹음까지 할 수 있나요?', '네. 학원 안의 녹음 스튜디오 THE ENOCH STUDIO에서 앨범 작업과 보컬 녹음까지 하는 프로페셔널반을 운영합니다. 레슨을 받던 곳에서 녹음과 음원 발매까지 이어 갈 수 있어요. 자세한 내용은 방문 상담에서 안내해 드려요.'),
    ('자작곡을 음원으로 녹음하고 발매할 수 있나요?', '네. 자작곡 음원은 전문 레코딩 스튜디오 THE ENOCH STUDIO에서 녹음하고 발매까지 할 수 있어요. THE ENOCH All in One 패키지로 저작권 · 실연자 협회 등록까지 이어 갑니다.'),
    ('선생님을 직접 고를 수 있나요?', '상담에서 배우려는 이유와 목표, 좋아하는 음악을 충분히 듣고, 그 이야기에 잘 맞는 선생님을 정해 드립니다. 한 사람에게 맞는 수업은 선생님과의 결이 맞을 때 시작된다고 생각하거든요.'),
    ('제가 가능한 요일 · 시간에 맞춰 수업할 수 있나요?', '가능한 한 원하시는 시간에 맞춰 드리려고 합니다. 다만 모든 수업이 선생님과 1:1로 진행되다 보니, 선생님별 수업 요일과 이미 정해진 수업 시간에 따라 조율이 필요할 때도 있어요. 상담 때 가능한 요일과 시간대를 알려 주시면, 그 안에서 맞는 시간을 함께 찾아 드립니다.'),
    ('결석하면 보강이 되나요?', '당일 결석은 보강이 어렵습니다. 1:1 수업은 선생님이 그 시간을 한 사람을 위해 비워 두는 방식이라서요. 일정이 바뀌면 미리 알려 주세요. 보강 일정을 함께 조율해 드려요.'),
    ('레슨은 한 번에 몇 분인가요?', '기초 입문은 30분, 취미 · 성인 레슨은 50분이에요. 모두 월 4회 기준입니다. 과정별 레슨비는 레슨비 표에 모두 공개해 두었어요.'),
    ('성인도 배울 수 있나요? 나이 제한이 있나요?', '모든 연령을 대상으로 합니다. 취미 50분 레슨은 주니어반 · 학생반 · 성인반으로 나뉘어 있어요.'),
    ('레슨 없는 날에도 연습할 수 있나요?', '수강생은 학원 연습실을 매일 1시간 무료로 이용할 수 있습니다. 운영시간 안에 이용해요.'),
    ('체험수업은 어떻게 예약하나요?', '네이버 플레이스에서 체험수업을 예약할 수 있습니다.'),
    ('상담은 어떻게 받나요?', '방문 상담은 네이버 톡톡 · 카카오톡 채널 · 전화(031 315 3666)로 예약할 수 있어요.'),
    ('운영시간은 어떻게 되나요?', '평일 13:00–22:00, 토요일 10:00–18:00, 일요일 휴무입니다.'),
]
KEY_FULL = [('서울예술대학교', '서울예술대'), ('동아방송예술대학교', '동아방송예술대'), ('호원대학교', '호원대'), ('서경대학교', '서경대'),
            ('한양대학교', '한양대 · ERICA'), ('경희대학교', '경희대'), ('홍익대학교', '홍익대'), ('백석예술대학교', '백석예술대'), ('여주대학교', '여주대')]

LANDINGS = [
    dict(
        slug='vocal', pre='v', ko='보컬', en='VOCAL', subj='Vocal', major='보컬',
        title='시흥 보컬학원 | 성인 취미·실용음악 입시 1:1 보컬레슨 - ENOCH',
        desc='시흥 은행동 ENOCH MUSIC ACADEMY. 성인 취미 보컬부터 실용음악과 입시까지 개인별 맞춤 1:1 보컬레슨을 진행합니다. 보컬 수업 및 체험수업 상담.',
        keywords='시흥 보컬학원, 은행동 보컬학원, 시흥 보컬레슨, 시흥 성인 보컬학원, 실용음악 보컬 입시, 대야역 보컬',
        hero=('images/학생/보컬메인_01.jpg', 800, None, (0.5, 0.5)),  # 2026 국제예대 합격생 (원장님 지정, 사진 속 글귀는 잘라냄)
        hero_alt='에녹실용음악학원 시흥점 보컬 수강생이 기타를 치며 노래하는 모습', hero_pos=('54% 0', '50% 20%'),
        h1='시흥 보컬학원, ENOCH 1:1 보컬레슨', disp='같은 노래도,<br>목소리마다 다르게.',
        sub='처음 노래를 배우는 성인부터 실용음악과 입시생까지, 모두 1:1 레슨으로.', ph_pos='52% 10%',
        intro_h2='노래를 배우는 이유는<br>모두 다릅니다.',
        intro=['누군가는 노래를 더 잘 부르고 싶어서, 누군가는 오랫동안 꿈꿔 온 음악을 시작하기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.',
               'ENOCH은 정해진 방식에 사람을 맞추기보다, 각자의 목소리와 목표에 맞춰 수업을 설계해요.'],
        prog_disp='A LESSON<br>FOR YOUR VOICE', prog_h2='목소리와 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'ADULT HOBBY VOCAL', '성인 취미 보컬 레슨', '이런 분께',
             ['노래를 처음 배우는 입문자', '음정과 박자를 개선하고 싶은 분', '좋아하는 노래를 더 자연스럽게 부르고 싶은 분', '자신만의 음색과 표현을 찾고 싶은 분'],
             '지금의 실력과 목표를 확인하고, 기초 발성부터 곡 표현까지 단계적으로 이어 갑니다.', ''),
            ('02', 'VOCAL ENTRANCE EXAM', '실용음악과 보컬 입시', '수업 내용',
             ['실용음악과 보컬 전공 준비', '대학별 입시 방향 분석', '발성 및 음역 개발', '자유곡과 지정곡 준비', '주기적인 모의고사와 피드백'],
             '학생의 강점과 보완할 점을 살펴 목표 대학에 맞춰 준비해요. ' + EXAM_LINE, EXAM_MORE),
            ('03', 'PROFESSIONAL VOCAL', '전문 보컬 트레이닝', '수업 내용',
             ['보컬 테크닉 향상', '장르별 보컬 표현', '녹음 및 모니터링', '무대 표현과 음악적 해석'],
             '자신의 음악적 방향에 맞춰, 더 깊이 있는 보컬 역량을 쌓는 과정.', '')],
        why_teach='방송 · 앨범 · 공연 현장에서 활동해 온 보컬 강사진이 가르쳐요.',
        why_img=('images/공간/보컬부스_03.jpg', 1000, 1.25, (0.6, 0.35)), why_alt='에녹실용음악학원 보컬 부스 콘덴서 마이크',
        step2=('VOICE ANALYSIS', '목소리 파악', '지금의 발성, 음역, 음정, 리듬을 살펴봐요.'),
        step_llm='목소리 파악(발성 · 음역 · 음정 · 리듬)',
        proc_h2='나의 목소리를<br>알아가는 과정.',
        fac_body='방송 · 앨범 · 공연 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 보컬 강사진입니다.',
        stage=('images/강사/무대_강사_01.jpg', '에녹실용음악학원 보컬 강사 무대 공연 모습'),  # 무대 위 강사진 (이름 없이, 원장님)
        story=('images/학생/스튜디오보컬_06.jpg', (0.45, 0.5), '에녹실용음악학원 스튜디오에서 노래하는 수강생'),  # 얼굴 가린 수강생 사진 (원장님 제공)
        studio=([1, 2, 3, 5], '스튜디오에서 노래하는 수강생들', '에녹실용음악학원 스튜디오에서 노래하는 수강생'),
        spaces=[('images/공간/보컬부스_01.jpg', 'booth', '보컬 레슨실', (0.4, 0.5)),
                ('images/공간/녹음부스_01.jpg', 'recording', '녹음 부스', (0.5, 0.4)),
                ('images/공간/무대_02.jpg', 'stage', '합주 무대', (0.5, 0.5)),
                ('images/공간/메인_기타보컬_01.jpg', 'lesson', '보컬 레슨', (0.5, 0.4)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 목소리에도<br>고유한 가능성이 있습니다.',
        faq=[('노래를 처음 시작하는데 괜찮을까요?', '괜찮습니다. 누구나 기초부터 시작하는 취미관이 따로 있고, 1:1 레슨이라 지금 내 실력에서 내 속도로 시작해요.'),
             ('음정이 불안하고 박자를 잘 못 맞춰도 배울 수 있나요?', '네. 1:1 레슨에서 지금의 발성 · 음정 · 리듬을 함께 살펴보고, 그에 맞춰 수업을 이어 갑니다.'),
             ('실용음악과 보컬 입시도 준비할 수 있나요?', '네. 보컬 전공 1:1 레슨과 함께 합주 · 화성학 · 미디작곡 단체 수업을 들을 수 있어요. ' + EXAM_LINE),
             ('좋아하는 노래로 수업할 수 있나요?', '물론입니다. 부르고 싶은 노래가 있다면 상담 때, 또는 선생님을 만났을 때 말씀해 주세요. 그 노래로 수업을 이어 갈 수 있어요.')],
        llm_target='노래를 처음 배우는 성인 · 취미생부터 실용음악과 보컬 입시생, 전문 보컬 트레이닝까지. 모든 보컬 수업은 1:1 개인 레슨',
        llm_link='시흥 보컬학원 페이지. 성인 취미 · 실용음악과 보컬 입시 · 전문 보컬 1:1 레슨, 보컬 강사진, 보컬 합격, 후기',
    ),
    dict(
        slug='guitar', pre='g', ko='기타', en='GUITAR', subj='Guitar', major='기타',
        title='시흥 기타학원 | 성인 취미·실용음악 입시 1:1 기타레슨 - ENOCH',
        desc='시흥 은행동 ENOCH MUSIC ACADEMY. 처음 기타를 잡는 성인 취미부터 실용음악과 기타 입시까지, 개인별 맞춤 1:1 기타레슨을 진행합니다. 기타 수업 및 체험수업 상담.',
        keywords='시흥 기타학원, 은행동 기타학원, 시흥 기타레슨, 시흥 성인 기타학원, 실용음악 기타 입시, 대야역 기타',
        hero=('images/공간/기타존_01.jpg', 1200, 1.5, (0.5, 0.55)),
        hero_alt='에녹실용음악학원 시흥점 기타 레슨실의 일렉 · 어쿠스틱 기타와 앰프', hero_pos=('50% 50%', '50% 60%'),
        h1='시흥 기타학원, ENOCH 1:1 기타레슨', disp='코드 하나에서,<br>한 곡까지.',
        sub='처음 기타를 잡는 성인부터 실용음악과 입시생까지, 모두 1:1 레슨으로.', ph_pos='50% 55%',
        intro_h2='기타를 배우는 이유는<br>모두 다릅니다.',
        intro=['누군가는 좋아하는 노래를 직접 연주해 보고 싶어서, 누군가는 오래 미뤄 둔 악기를 다시 잡기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.',
               'ENOCH은 정해진 진도에 사람을 맞추기보다, 각자의 손과 목표에 맞춰 수업을 설계해요.'],
        prog_disp='A LESSON<br>FOR YOUR SOUND', prog_h2='손과 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'HOBBY GUITAR', '성인 · 취미 기타 레슨', '이런 분께',
             ['기타를 처음 잡는 입문자', '코드는 알지만 한 곡을 끝까지 치기 어려운 분', '좋아하는 노래를 반주하며 부르고 싶은 분', '어쿠스틱 · 일렉 중 원하는 방향으로 배우고 싶은 분'],
             '지금의 실력과 목표를 확인하고, 기본 코드와 리듬부터 한 곡 완주까지 단계적으로 이어 갑니다.', ''),
            ('02', 'GUITAR ENTRANCE EXAM', '실용음악과 기타 입시', '수업 내용',
             ['실용음악과 기타 전공 준비', '자유곡 준비', '주기적인 모의고사와 피드백', '합주 · 화성학 단체 수업 연계'],
             '학생의 강점과 보완할 점을 살펴 목표 학교에 맞춰 준비해요. ' + EXAM_LINE, EXAM_MORE),
            ('03', 'PROFESSIONAL GUITAR', '전문 기타 트레이닝', '수업 내용',
             ['연주 테크닉 향상', '장르별 연주 표현', '합주와 무대 연주'],
             '무대와 작업을 준비하는 사람을 위한 과정입니다.', '')],
        why_teach='공연 · 앨범 세션 현장에서 활동해 온 기타 강사진이 가르쳐요.',
        why_img=('images/공간/기타앰프_01.jpg', 1000, 1.25, (0.5, 0.6)), why_alt='에녹실용음악학원 기타 레슨실 앰프와 일렉 기타',
        step2=('LEVEL CHECK', '연주 수준 파악', '지금의 코드, 리듬, 연주 습관을 살펴봐요.'),
        step_llm='연주 수준 파악(코드 · 리듬 · 연주 습관)',
        proc_h2='나의 소리를<br>만들어 가는 과정.',
        fac_body='무대와 녹음 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 기타 강사진입니다.',
        stage=None,
        story=('images/학생/스튜디오보컬_05.jpg', (0.5, 0.5), '에녹실용음악학원 스튜디오에서 기타를 치며 노래하는 수강생'),
        studio=None,
        spaces=[('images/공간/기타랙_01.jpg', 'rack', '기타 레슨실', (0.4, 0.6)),
                ('images/공간/녹음부스_01.jpg', 'recording', '녹음 부스', (0.5, 0.4)),
                ('images/공간/무대_01.png', 'stage', '합주 무대', (0.5, 0.6)),
                ('images/공간/기타피아노_01.jpg', 'room', '레슨실', (0.6, 0.5)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 연주에도<br>고유한 소리가 있습니다.',
        faq=[('기타를 한 번도 잡아 본 적 없는데 괜찮을까요?', '괜찮습니다. 누구나 기초부터 시작하는 취미관이 따로 있고, 1:1 레슨이라 지금 내 실력에서 내 속도로 시작해요.'),
             ('코드만 조금 아는데, 어디서부터 배우나요?', '1:1 레슨에서 지금의 코드 · 리듬 · 연주 습관을 함께 살펴보고, 그에 맞춰 수업을 이어 갑니다.'),
             ('실용음악과 기타 입시도 준비할 수 있나요?', '네. 기타 전공 1:1 레슨과 함께 합주 · 화성학 · 미디작곡 단체 수업을 들을 수 있어요. ' + EXAM_LINE),
             ('어쿠스틱 기타와 일렉 기타, 둘 다 배울 수 있나요?', '네, 둘 다 배울 수 있습니다. 좋아하는 음악과 목표에 맞춰 상담 때 방향을 정해요.'),
             ('악기가 없어도 시작할 수 있나요?', '네, 악기가 없어도 시작할 수 있습니다. 수업에 필요한 악기는 학원에서 대여해 드려요.'),
             ('좋아하는 곡으로 수업할 수 있나요?', '물론입니다. 치고 싶은 곡이 있다면 상담 때, 또는 선생님을 만났을 때 말씀해 주세요. 그 곡으로 수업을 이어 갈 수 있어요.')],
        llm_target='기타를 처음 잡는 성인 · 취미생부터 실용음악과 기타 입시생, 전문 과정까지. 어쿠스틱 · 일렉. 모든 기타 수업은 1:1 개인 레슨',
        llm_link='시흥 기타학원 페이지. 성인 · 취미 기타 · 실용음악과 기타 입시 · 전문 기타 1:1 레슨, 기타 강사진, 기타 합격, 후기',
    ),
    dict(
        slug='drum', pre='d', ko='드럼', en='DRUM', subj='Drum', major='드럼',
        title='시흥 드럼학원 | 성인 취미·실용음악 입시 1:1 드럼레슨 - ENOCH',
        desc='시흥 은행동 ENOCH MUSIC ACADEMY. 처음 스틱을 잡는 성인 취미부터 실용음악과 드럼 입시까지, 개인별 맞춤 1:1 드럼레슨을 진행합니다. 드럼 수업 및 체험수업 상담.',
        keywords='시흥 드럼학원, 은행동 드럼학원, 시흥 드럼레슨, 시흥 성인 드럼학원, 실용음악 드럼 입시, 대야역 드럼',
        hero=('images/공간/드럼룸_01.jpg', 1200, 1.5, (0.5, 0.6)),
        hero_alt='에녹실용음악학원 시흥점 드럼 레슨실의 드럼 세트와 마이크', hero_pos=('50% 50%', '50% 60%'),
        h1='시흥 드럼학원, ENOCH 1:1 드럼레슨', disp='곡 전체를<br>움직이는 박.',
        sub='처음 스틱을 잡는 성인부터 실용음악과 입시생까지, 모두 1:1 레슨으로.', ph_pos='50% 60%',
        intro_h2='드럼을 배우는 이유는<br>모두 다릅니다.',
        intro=['누군가는 좋아하는 곡에 맞춰 직접 쳐 보고 싶어서, 누군가는 오래 미뤄 둔 악기를 시작하기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.',
               'ENOCH은 정해진 진도에 사람을 맞추기보다, 각자의 박과 목표에 맞춰 수업을 설계해요.'],
        prog_disp='A LESSON<br>FOR YOUR GROOVE', prog_h2='박과 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'HOBBY DRUM', '성인 · 취미 드럼 레슨', '이런 분께',
             ['스틱을 처음 잡는 입문자', '좋아하는 곡에 맞춰 연주해 보고 싶은 분', '박이 자꾸 밀리거나 당겨지는 분', '밴드 합주를 해 보고 싶은 분'],
             '지금의 실력과 목표를 확인하고, 기본 박과 리듬부터 한 곡 연주까지 단계적으로 이어 갑니다.', ''),
            ('02', 'DRUM ENTRANCE EXAM', '실용음악과 드럼 입시', '수업 내용',
             ['실용음악과 드럼 전공 준비', '예고 · 대학 입시 준비', '자유곡 준비', '주기적인 모의고사와 피드백', '합주 · 화성학 단체 수업 연계'],
             '학생의 강점과 보완할 점을 살펴 목표 학교에 맞춰 준비해요. ' + EXAM_LINE, EXAM_MORE),
            ('03', 'PROFESSIONAL DRUM', '전문 드럼 트레이닝', '수업 내용',
             ['연주 테크닉 향상', '장르별 연주 표현', '합주와 무대 연주'],
             '무대와 작업을 준비하는 사람을 위한 과정입니다.', '')],
        why_teach='대학 출강과 공연 · 투어 세션 현장을 거친 드럼 강사진이 가르쳐요.',
        why_img=('images/공간/드럼룸_02.jpg', 1000, 1.25, (0.45, 0.6)), why_alt='에녹실용음악학원 드럼 레슨실 심벌과 드럼 마이크',
        step2=('LEVEL CHECK', '연주 수준 파악', '지금의 박, 리듬, 연주 습관을 살펴봐요.'),
        step_llm='연주 수준 파악(박 · 리듬 · 연주 습관)',
        proc_h2='나의 박을<br>만들어 가는 과정.',
        fac_body='대학 출강과 무대 · 투어 현장을 거치며, 오랜 시간 학생을 가르쳐 온 드럼 강사진입니다.',
        real=dict(  # 리얼 드럼 vs 전자드럼 (output/블로그_리얼드럼 내용, 2026-12-31 원장님 요청)
            img=('images/공간/드럼세트_01.jpg', (0.4, 0.6), '에녹실용음악학원 시흥점 드럼 레슨실의 어쿠스틱 드럼 세트'),
            h2='전자드럼 말고,<br>리얼 드럼으로 배우는 이유.',
            intro=['ENOCH 드럼 레슨실에는 마이크가 걸린 실제 어쿠스틱 드럼 세트가 놓여 있습니다.',
                   '전자드럼이 나쁘다는 이야기는 아니에요. 소리가 작고 헤드폰을 끼면 밤에도 칠 수 있어서, 집에서 꾸준히 연습하기에는 좋은 악기입니다. 다만 배우는 시간만큼은 리얼 드럼 앞에 앉는 편이 낫다고 봐요.'],
            cmp=[('소리', '치는 자리와 세기에 따라 계속 달라지는 소리', '패드가 받은 신호로 저장된 소리를 냄 (기종마다 차이)'),
                 ('손의 느낌', '헤드와 심벌이 실제로 울리며 돌아오는 반발', '고무 패드 · 메시 헤드의 반발, 실제와 조금 다름'),
                 ('듣는 소리', '방 안에서 몸으로 울리는 실제 음량', '헤드폰 · 스피커로 듣는 소리, 볼륨 조절 가능'),
                 ('음량', '매우 큼, 방음된 공간이 필요', '작음, 집에서도 연습 가능'),
                 ('놓인 곳', '공연장 · 합주실 · 입시 실기 시험장 대부분', '집 연습')],
            why=[('세게, 여리게. 그 사이가 들립니다', '스네어 가운데를 칠 때와 가장자리를 칠 때, 심벌 끝을 스칠 때와 가운데를 칠 때. 리얼 드럼은 전부 다른 소리를 냅니다. 드럼을 잘 친다는 건 결국 이 사이를 다룰 줄 안다는 것. 크게 치는 것보다 여리게 치는 게 더 어렵거든요.'),
                 ('손에 돌아오는 느낌이 다릅니다', '전자드럼으로만 연습하다 리얼 드럼 앞에 앉으면, 스틱이 튕겨 나오는 느낌과 소리 크기가 달라 당황하기 쉬워요. 내가 얼마나 크게 치고 있는지도 리얼 드럼 앞에서 더 정확하게 알게 됩니다.'),
                 ('무대와 시험장에 놓인 건, 대부분 리얼 드럼', '공연장, 합주실, 입시 실기 시험장까지. 평소에도 같은 악기에 익숙해져 있어야 연습한 만큼 그 자리에서 칠 수 있습니다. 입시 과정에서는 시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행해요.')],
            note='대신 리얼 드럼은 소리가 커서, 집에서는 거의 칠 수 없습니다. 그래서 학원 연습실에서 드럼 연습을 할 수 있게 해 두었어요. 수강생은 연습실을 매일 1시간 무료로 이용합니다.',
        ),
        stage=None, story=None, studio=None,
        spaces=[('images/공간/드럼스튜디오_01.jpg', 'studio', '드럼 스튜디오', (0.5, 0.5)),
                ('images/공간/드럼세트_01.jpg', 'set', '드럼 레슨실', (0.4, 0.6)),
                ('images/공간/무대드럼_01.jpg', 'stage', '무대 드럼', (0.5, 0.6)),
                ('images/공간/녹음부스_01.jpg', 'recording', '녹음 부스', (0.5, 0.4)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 박에도<br>고유한 그루브가 있습니다.',
        faq=[('드럼을 처음 쳐 보는데 괜찮을까요?', '괜찮습니다. 누구나 기초부터 시작하는 취미관이 따로 있고, 1:1 레슨이라 지금 내 실력에서 내 속도로 시작해요.'),
             ('박자감이 없는 편인데 배울 수 있나요?', '네. 1:1 레슨에서 지금의 박 · 리듬 · 연주 습관을 함께 살펴보고, 그에 맞춰 수업을 이어 갑니다.'),
             ('실용음악 예고 · 대학 드럼 입시도 준비할 수 있나요?', '네. 드럼 전공 1:1 레슨과 함께 합주 · 화성학 · 미디작곡 단체 수업을 들을 수 있어요. ' + EXAM_LINE),
             ('완전히 처음인데, 바로 리얼 드럼으로 배워도 되나요?', '네. 처음이라서 오히려 리얼 드럼 소리를 먼저 들어 보셨으면 해요. 어디서부터 시작할지는 사람마다 달라서, 진도도 한 사람에게 맞춰 정합니다.'),
             ('집에 전자드럼이 있어요. 그래도 학원을 다녀야 할까요?', '집 연습은 전자드럼으로 그대로 하셔도 괜찮습니다. 레슨 시간에는 리얼 드럼으로 세기와 소리를 확인하고, 집에서는 전자드럼으로 손에 익히는 식으로 나눠 쓰면 돼요. 둘 중 하나만 고르실 필요는 없습니다.'),
             ('집에 드럼이 없는데, 연습은 어디서 하나요?', '학원 연습실에서 드럼 연습을 할 수 있습니다. 수강생은 연습실을 매일 1시간 무료로 이용해요.'),
             ('악기가 없어도 시작할 수 있나요?', '네, 악기가 없어도 시작할 수 있습니다. 수업에 필요한 악기는 학원에서 대여해 드려요.'),
             ('좋아하는 곡으로 수업할 수 있나요?', '물론입니다. 치고 싶은 곡이 있다면 상담 때, 또는 선생님을 만났을 때 말씀해 주세요. 그 곡으로 수업을 이어 갈 수 있어요.')],
        llm_target='스틱을 처음 잡는 성인 · 취미생부터 실용음악 예고 · 대학 드럼 입시생, 전문 과정까지. 모든 드럼 수업은 1:1 개인 레슨',
        llm_link='시흥 드럼학원 페이지. 성인 · 취미 드럼 · 실용음악과 드럼 입시 · 전문 드럼 1:1 레슨, 드럼 강사진, 드럼 합격, 후기',
    ),
    dict(
        slug='bass', pre='b', ko='베이스', en='BASS', subj='Bass', major='베이스',
        title='시흥 베이스학원 | 성인 취미·실용음악 입시 1:1 베이스레슨 - ENOCH',
        desc='시흥 은행동 ENOCH MUSIC ACADEMY. 처음 베이스를 잡는 성인 취미부터 실용음악과 베이스 입시까지, 개인별 맞춤 1:1 베이스레슨을 진행합니다. 베이스 수업 및 체험수업 상담.',
        keywords='시흥 베이스학원, 은행동 베이스학원, 시흥 베이스레슨, 시흥 성인 베이스, 실용음악 베이스 입시, 대야역 베이스',
        hero=('images/공간/기타랙_01.jpg', 1200, 1.5, (0.4, 0.6)),
        hero_alt='에녹실용음악학원 시흥점 레슨실의 베이스 · 기타와 앰프', hero_pos=('50% 50%', '50% 60%'),
        h1='시흥 베이스학원, ENOCH 1:1 베이스레슨', disp='곡을 아래에서<br>받치는 소리.',
        sub='처음 베이스를 잡는 성인부터 실용음악과 입시생까지, 모두 1:1 레슨으로.', ph_pos='45% 60%',
        intro_h2='베이스를 배우는 이유는<br>모두 다릅니다.',
        intro=['누군가는 좋아하는 곡의 낮은 소리를 직접 연주해 보고 싶어서, 누군가는 밴드에서 함께 연주하기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.',
               'ENOCH은 정해진 진도에 사람을 맞추기보다, 각자의 손과 목표에 맞춰 수업을 설계해요.'],
        prog_disp='A LESSON<br>FOR YOUR LOW END', prog_h2='손과 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'HOBBY BASS', '성인 · 취미 베이스 레슨', '이런 분께',
             ['베이스를 처음 잡는 입문자', '좋아하는 곡의 베이스 라인을 연주해 보고 싶은 분', '밴드 합주를 해 보고 싶은 분', '리듬을 탄탄하게 다지고 싶은 분'],
             '지금의 실력과 목표를 확인하고, 기본 리듬과 운지부터 한 곡 연주까지 단계적으로 이어 갑니다.', ''),
            ('02', 'BASS ENTRANCE EXAM', '실용음악과 베이스 입시', '수업 내용',
             ['실용음악과 베이스 전공 준비', '예고 · 대학 입시 준비', '자유곡 준비', '주기적인 모의고사와 피드백', '합주 · 화성학 단체 수업 연계'],
             '학생의 강점과 보완할 점을 살펴 목표 학교에 맞춰 준비해요. ' + EXAM_LINE, EXAM_MORE),
            ('03', 'PROFESSIONAL BASS', '전문 베이스 트레이닝', '수업 내용',
             ['연주 테크닉 향상', '장르별 연주 표현', '합주와 무대 연주'],
             '무대와 작업을 준비하는 사람을 위한 과정입니다.', '')],
        why_teach='앨범 녹음과 공연 세션 현장에서 활동해 온 베이스 강사진이 가르쳐요.',
        why_img=('images/공간/기타앰프_01.jpg', 1000, 1.25, (0.5, 0.6)), why_alt='에녹실용음악학원 레슨실 앰프',
        step2=('LEVEL CHECK', '연주 수준 파악', '지금의 리듬, 운지, 연주 습관을 살펴봐요.'),
        step_llm='연주 수준 파악(리듬 · 운지 · 연주 습관)',
        proc_h2='나의 리듬을<br>만들어 가는 과정.',
        fac_body='앨범 녹음과 무대 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 베이스 강사진입니다.',
        stage=None, story=None, studio=None,
        spaces=[('images/공간/무대_01.png', 'stage', '합주 무대', (0.5, 0.6)),
                ('images/공간/기타랙_01.jpg', 'rack', '레슨실', (0.4, 0.6)),
                ('images/공간/녹음부스_01.jpg', 'recording', '녹음 부스', (0.5, 0.4)),
                ('images/공간/기타피아노_01.jpg', 'room', '레슨실', (0.6, 0.5)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 연주에도<br>곡을 받치는 힘이 있습니다.',
        faq=[('베이스를 처음 잡아 보는데 괜찮을까요?', '괜찮습니다. 누구나 기초부터 시작하는 취미관이 따로 있고, 1:1 레슨이라 지금 내 실력에서 내 속도로 시작해요.'),
             ('기타를 쳐 본 적이 없어도 베이스를 배울 수 있나요?', '네. 1:1 레슨에서 지금의 리듬 · 운지 · 연주 습관을 함께 살펴보고, 그에 맞춰 수업을 이어 갑니다.'),
             ('실용음악 예고 · 대학 베이스 입시도 준비할 수 있나요?', '네. 베이스 전공 1:1 레슨과 함께 합주 · 화성학 · 미디작곡 단체 수업을 들을 수 있어요. ' + EXAM_LINE),
             ('악기가 없어도 시작할 수 있나요?', '네, 악기가 없어도 시작할 수 있습니다. 수업에 필요한 악기는 학원에서 대여해 드려요.'),
             ('좋아하는 곡으로 수업할 수 있나요?', '물론입니다. 치고 싶은 곡이 있다면 상담 때, 또는 선생님을 만났을 때 말씀해 주세요. 그 곡으로 수업을 이어 갈 수 있어요.')],
        llm_target='베이스를 처음 잡는 성인 · 취미생부터 실용음악 예고 · 대학 베이스 입시생, 전문 과정까지. 모든 베이스 수업은 1:1 개인 레슨',
        llm_link='시흥 베이스학원 페이지. 성인 · 취미 베이스 · 실용음악과 베이스 입시 · 전문 베이스 1:1 레슨, 베이스 강사진, 베이스 합격, 자주 묻는 질문',
    ),
    dict(
        slug='piano', pre='p', ko='피아노', en='PIANO', subj='Piano', subj_in=True, major='피아노',
        title='시흥 피아노학원 | 성인 취미·재즈·반주·실용음악 입시 1:1 피아노레슨 - ENOCH',
        desc='시흥 은행동 ENOCH MUSIC ACADEMY. 재즈 · CCM · 교회 반주 · 코드 반주 · 뉴에이지 · 클래식, 악보를 모르는 성인 취미부터 실용음악과 피아노 입시까지 1:1 피아노레슨. 키즈반 · 시니어반 운영.',
        keywords='시흥 피아노학원, 은행동 피아노학원, 시흥 성인 피아노, 시흥 재즈피아노, 교회 반주 레슨, 코드 반주, 실용음악 피아노 입시, 대야역 피아노',
        hero=('images/공간/피아노방_01.jpg', 1200, 1.5, (0.4, 0.6)),
        hero_alt='에녹실용음악학원 시흥점 피아노 레슨실', hero_pos=('50% 50%', '50% 60%'),
        h1='시흥 피아노학원, ENOCH 1:1 피아노레슨', disp='멜로디와 화성을,<br>두 손으로.',
        sub='악보를 모르는 성인부터 실용음악과 입시생까지, 모두 1:1 레슨으로.', ph_pos='40% 60%',
        intro_h2='피아노를 배우는 이유는<br>모두 다릅니다.',
        intro=['누군가는 좋아하는 곡 한 곡을 끝까지 쳐 보고 싶어서, 누군가는 오래 쉬었던 피아노를 다시 시작하기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.',
               '재즈 피아노 · CCM · 교회 반주 · 코드 반주 · 뉴에이지 · 클래식. ENOCH은 원하는 장르와 목표에 맞춰 수업을 설계해요.'],
        prog_disp='A LESSON<br>FOR YOUR HANDS', prog_h2='장르와 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'HOBBY PIANO', '취미 · 성인 피아노 레슨', '이런 분께',
             ['악보를 모르는 입문자', '예전에 배웠다가 오래 쉰 분', '원하는 곡 한 곡을 정해 끝까지 쳐 보고 싶은 분', '교회 반주 · 코드 반주를 배우고 싶은 분', '재즈 · CCM · 뉴에이지 · 클래식을 치고 싶은 분'],
             '악보를 모르는 분도 천천히, 꼼꼼하게 가르칩니다. 체계적인 커리큘럼으로 누구나 쉽고 재미있게. 모든 연령이 배울 수 있고, 키즈반과 시니어반도 운영해요.', ''),
            ('02', 'PIANO ENTRANCE EXAM', '실용음악과 피아노 입시', '수업 내용',
             ['원하는 학교를 목표로 한 입시곡 준비', '초견 대비', '장르별 대비 — 스윙 · 펑크 · 팝 · 보사노바 · 발라드', '리듬감 · 다이나믹 · 터치까지 세밀하게', '주기적인 모의고사와 피드백'],
             '체계적인 커리큘럼으로 원하는 학교를 목표로 준비합니다. 밀착 케어로 부족한 부분은 계속 채우고, 리듬감과 다이나믹, 터치까지 꼼꼼하게 봐요. 매년 상위권 학교 합격생을 배출하고 있습니다.', EXAM_MORE),
            ('03', 'PROFESSIONAL PIANO', '전문 피아노 트레이닝', '수업 내용',
             ['장르별 연주 — 재즈 · CCM · 뉴에이지 · 클래식', '교회 반주 · 코드 반주', '합주와 무대 연주'],
             '무대와 작업을 준비하는 사람을 위한 과정입니다. 체계적인 커리큘럼으로 쉽고 재미있게, 모든 연령이 배울 수 있어요.', '')],
        why_teach='재즈 연주와 반주, 작곡 현장에서 활동해 온 피아노 강사진이 가르쳐요.',
        why_img=('images/공간/피아노_03.jpg', 1000, 1.25, (0.5, 0.5)), why_alt='에녹실용음악학원 피아노 건반',
        step2=('LEVEL CHECK', '연주 수준 파악', '지금의 악보 읽기, 리듬, 터치를 살펴봐요.'),
        step_llm='연주 수준 파악(악보 읽기 · 리듬 · 터치)',
        proc_h2='나의 손으로<br>곡을 완성해 가는 과정.',
        fac_body='재즈 무대와 반주, 작곡 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 피아노 강사진입니다.',
        stage=None, story=None, studio=None,
        spaces=[('images/공간/IMG_5189.jpg', 'keys', '피아노 레슨', (0.62, 1.0)),
                ('images/공간/피아노룸_01.jpg', 'room', '피아노 레슨실', (0.7, 0.6)),
                ('images/공간/피아노_01.jpg', 'inside', '피아노', (0.4, 0.5)),
                ('images/공간/무대_02.jpg', 'stage', '합주 무대', (0.5, 0.5)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 손에도<br>고유한 소리가 있습니다.',
        faq=[('악보를 전혀 못 읽는데 괜찮을까요?', '괜찮습니다. 악보를 모르는 분도 천천히, 꼼꼼하게 가르쳐요. 체계적인 커리큘럼으로 누구나 쉽고 재미있게 시작할 수 있습니다.'),
             ('예전에 배우다가 오래 쉬었는데 다시 시작할 수 있나요?', '물론입니다. 1:1 레슨이라 지금 남아 있는 실력에서 다시 시작해요.'),
             ('어떤 장르를 배울 수 있나요?', '재즈 피아노, CCM, 교회 반주, 코드 반주, 뉴에이지, 클래식 모두 가능합니다. 원하는 곡 한 곡을 정해 그 곡을 치는 수업도 할 수 있어요.'),
             ('키즈반이나 시니어반도 있나요?', '네. 모든 연령이 배울 수 있고, 키즈반과 시니어반도 운영하고 있습니다.'),
             ('실용음악과 피아노 입시도 준비할 수 있나요?', '네. 원하는 학교를 목표로 입시곡과 초견, 스윙 · 펑크 · 팝 · 보사노바 · 발라드 같은 장르별 대비까지 체계적인 커리큘럼으로 준비합니다. 리듬감 · 다이나믹 · 터치까지 꼼꼼하게 보고, 밀착 케어로 부족한 부분을 계속 채워요. ' + EXAM_LINE),
             ('좋아하는 곡으로 수업할 수 있나요?', '물론입니다. 치고 싶은 곡이 있다면 상담 때, 또는 선생님을 만났을 때 말씀해 주세요. 그 곡으로 수업을 이어 갈 수 있어요.')],
        llm_target='악보를 모르는 성인 · 취미생, 오래 쉬었다 다시 시작하는 분부터 실용음악과 피아노 입시생까지. 재즈 피아노 · CCM · 교회 반주 · 코드 반주 · 뉴에이지 · 클래식. 키즈반 · 시니어반 운영. 모든 피아노 수업은 1:1 개인 레슨',
        llm_link='시흥 피아노학원 페이지. 재즈 · CCM · 반주 · 뉴에이지 · 클래식, 성인 취미 · 키즈 · 시니어 · 실용음악과 피아노 입시 1:1 레슨, 피아노 강사진, 피아노 합격, 자주 묻는 질문',
    ),
    dict(
        slug='midi', pre='m', ko='미디', res_label='미디 · 작곡', en='MIDI', subj='MIDI', subj_any=('MIDI', '작곡'), major=('미디', '작곡'), rv='미디',
        title='시흥 미디학원 | 미디 작곡 취미·전문·실용음악 입시 1:1 미디레슨 - ENOCH',
        desc='시흥 은행동 미디학원 ENOCH MUSIC ACADEMY. 미디를 처음 하는 취미반부터 전문반, 실용음악과 미디 · 작곡 입시까지 1:1 레슨. 미디 프로그램 조작부터 AI를 활용한 작곡까지.',
        keywords='시흥 미디학원, 은행동 미디학원, 시흥 미디작곡, 대야역 미디학원, 시흥 미디 레슨, AI 작곡 배우기, 실용음악 작곡 입시, 대야역 미디',
        hero=('images/공간/작곡실_01.jpg', 1200, 1.5, (0.5, 0.6)),
        hero_alt='에녹실용음악학원 시흥점 작곡 · 미디 작업실', hero_pos=('50% 50%', '50% 60%'),
        h1='시흥 미디학원, ENOCH 1:1 미디레슨', disp='한 곡을<br>끝까지 만드는 법.',
        sub='미디를 처음 여는 사람부터 실용음악과 입시생까지, 모두 1:1 레슨으로.', ph_pos='50% 60%',
        intro_h2='곡을 만드는 이유는<br>모두 다릅니다.',
        intro=['누군가는 머릿속 멜로디를 한 곡으로 만들어 보고 싶어서, 누군가는 내 연주와 노래에 반주를 입히기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.',
               '요즘은 미디 · 작곡 전공이 아니어도, 다른 악기를 전공하거나 연주하는 사람에게 미디가 필수가 되었어요. 배울 수 있다면 배워 두기를 권합니다.',
               'ENOCH은 정해진 진도에 사람을 맞추기보다, 각자의 음악과 목표에 맞춰 수업을 설계해요.'],
        prog_disp='A LESSON<br>FOR YOUR SONG', prog_h2='음악과 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'HOBBY MIDI', '취미 미디 작곡', '이런 분께',
             ['미디를 완전히 처음 해 보는 분', '악기를 다루지 못해도 곡을 만들어 보고 싶은 분', '내 연주나 노래에 반주를 만들고 싶은 분', 'AI를 활용한 작곡이 궁금한 분'],
             '미디를 처음 하는 분에게 맞춘 수업입니다. 미디 프로그램 조작하는 법부터 아주 쉽고 재미있게 알려 드려요. AI를 활용한 작곡도 함께 배울 수 있습니다.', ''),
            ('02', 'MIDI ENTRANCE EXAM', '실용음악과 미디 · 작곡 입시', '수업 내용',
             ['실용음악과 작곡 · 미디 전공 준비', '체계적인 커리큘럼으로 목표 학교 대비', '선생님 추천으로 입시에 맞는 장비 세팅', '주기적인 모의고사와 피드백', '합주 · 화성학 단체 수업 연계'],
             '체계적인 커리큘럼과 그동안 미디 · 작곡 전공 합격생을 보내 온 노하우로, 목표 학교에 맞춰 준비해요. ' + EXAM_LINE, EXAM_MORE),
            ('03', 'PROFESSIONAL MIDI', '전문 미디 작곡', '수업 내용',
             ['미디 프로그램 심화 활용', 'AI를 활용한 작곡', '한 곡 완성까지'],
             '곡 작업을 더 깊이 준비하는 사람을 위한 과정입니다. AI를 활용한 작곡도 함께 배울 수 있어요.', '')],
        why_teach='웹툰 · 광고 · 음원 작업 현장에서 활동해 온 미디 · 작곡 강사진이 가르쳐요.',
        why_img=('images/공간/미디룸_02.jpg', 1000, 1.25, (0.5, 0.5)), why_alt='에녹실용음악학원 미디 작업실',
        step2=('LEVEL CHECK', '작업 수준 파악', '지금의 미디 프로그램 사용, 작곡 경험과 목표를 살펴봐요.'),
        step_llm='작업 수준 파악(미디 프로그램 사용 · 작곡 경험 · 목표)',
        proc_h2='나의 곡을<br>완성해 가는 과정.',
        fac_body='음원 · 광고 · 공연 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 미디 · 작곡 강사진입니다.',
        stage=None, story=None, studio=None,
        spaces=[('images/공간/미디룸_01.jpg', 'room', '미디 작업실', (0.5, 0.5)),
                ('images/공간/작곡실_01.jpg', 'comp', '작곡실', (0.5, 0.6)),
                ('images/공간/녹음부스_01.jpg', 'recording', '녹음 부스', (0.5, 0.4)),
                ('images/공간/무대_02.jpg', 'stage', '합주 무대', (0.5, 0.5)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 머릿속 멜로디도<br>한 곡이 될 수 있습니다.',
        faq=[('미디를 완전히 처음 해 보는데 괜찮을까요?', '괜찮습니다. 취미반은 미디를 처음 하는 분에게 맞춘 수업이에요. 미디 프로그램 조작하는 법부터 아주 쉽고 재미있게 알려 드립니다.'),
             ('악기를 다룰 줄 몰라도 작곡할 수 있나요?', '충분히 가능합니다. 악기를 다루지 못해도, 음악을 향한 열정만 있다면 작곡을 시작할 수 있어요. 필요한 것은 1:1 레슨에서 하나씩 채워 갑니다.'),
             ('AI를 활용한 작곡도 배울 수 있나요?', '네. 취미반과 전문반 모두 AI를 활용한 작곡을 함께 배울 수 있습니다.'),
             ('다른 악기를 하는데, 미디도 배워 두는 게 좋을까요?', '권해 드려요. 요즘은 미디 · 작곡 전공이 아니어도, 다른 악기를 전공하거나 연주하는 사람에게 미디가 필수가 되었습니다. 배울 수 있다면 배워 두는 것을 추천해요.'),
             ('컴퓨터나 장비를 꼭 사야 하나요?', '당장 마련하지 못해도 괜찮습니다. 학원에서 대여해 드리는 장비로 수업할 수 있어요. 입시반은 선생님의 추천을 받아, 입시에 가장 잘 맞는 장비 세팅을 할 수 있도록 도와 드립니다.'),
             ('실용음악과 미디 · 작곡 입시도 준비할 수 있나요?', '네. 체계적인 커리큘럼과 그동안 미디 · 작곡 전공 합격생을 보내 온 노하우로, 목표 학교에 맞춰 준비합니다. 1:1 레슨과 함께 합주 · 화성학 단체 수업도 들을 수 있어요. ' + EXAM_LINE),
             ('입시까지 남은 기간이 얼마 안 되는데, 가능할까요?', '남은 기간이 짧아도, 합격할 수 있도록 끝까지 최선을 다해 돕습니다. 체계적인 커리큘럼이 있고, 그동안 미디 · 작곡 전공으로 많은 학생을 학교에 보낸 노하우가 있어요. 그 위에 학생의 열정이 더해진다면, 짧은 기간에도 충분히 도전해 볼 수 있습니다.')],
        llm_target='미디를 처음 하는 취미생, 악기를 다루지 못하는 분, 다른 악기 전공자부터 실용음악과 미디 · 작곡 입시생, 전문 과정까지. 미디 프로그램 조작, AI를 활용한 작곡. 모든 수업은 1:1 개인 레슨',
        llm_link='시흥 미디학원 페이지. 취미 · 전문 · 실용음악과 입시 1:1 미디 작곡 레슨, AI 활용 작곡, 장비 대여, 미디 · 작곡 강사진, 합격, 자주 묻는 질문',
    ),
    dict(
        slug='composition', pre='c', ko='작곡', en='COMPOSITION', subj='작곡', subj_any=('작곡', 'Singer-Songwriter'), major=('작곡', '싱어송라이터'), rv='작곡',
        title='시흥 작곡학원 | 싱어송라이터·피아노 작곡·실용음악 입시 1:1 작곡레슨 - ENOCH',
        desc='시흥 은행동 작곡학원 ENOCH MUSIC ACADEMY. 싱어송라이터 · 화성 중심 작곡과 악기 중심 작곡, 실용음악과 싱어송라이터 · 피아노 작곡 입시까지 1:1 레슨. 한 과목부터 시작해도 괜찮습니다.',
        keywords='시흥 작곡학원, 은행동 작곡학원, 대야역 작곡학원, 시흥 작곡 레슨, 시흥 송라이팅, 시흥 싱어송라이터, 송라이팅 레슨, 화성학, 피아노 작곡 입시, 실용음악 작곡 입시, 대야역 작곡',
        hero=('images/공간/피아노룸_01.jpg', 1200, 1.5, (0.72, 0.6)),
        hero_alt='에녹실용음악학원 시흥점 피아노가 있는 작곡 레슨실', hero_pos=('50% 50%', '50% 60%'),
        h1='시흥 작곡학원, ENOCH 1:1 작곡레슨', disp='머릿속 멜로디를,<br>한 곡으로.',
        sub='내 노래를 처음 써 보는 사람부터 작곡 전공 입시생까지, 모두 1:1 레슨으로.', ph_pos='70% 60%',
        intro_h2='곡을 쓰는 이유는<br>모두 다릅니다.',
        intro=['누군가는 내 이야기를 담은 노래를 직접 써 보고 싶어서, 누군가는 연주하는 악기로 곡을 만들기 위해, 누군가는 실용음악과 작곡 입시라는 목표를 향해 이곳을 찾습니다.',
               '싱어송라이터 · 화성 중심 작곡과 악기 중심 작곡, 입시반의 싱어송라이터 작곡과 피아노 작곡까지. 미디 작곡과는 또 다른 길이라, 각각에 맞춰 따로 준비해요.',
               '처음부터 모든 수업을 듣기 부담스럽다면, 한 과목만 먼저 수강하며 차차 나를 알아 가는 것으로 시작해도 괜찮습니다.'],
        prog_disp='A LESSON<br>FOR YOUR STORY', prog_h2='방향과 목표에 맞춘<br>세 가지 과정.',
        programs=[
            ('01', 'HOBBY · PRO COMPOSITION', '취미 · 전문 작곡', '두 가지 방향',
             ['싱어송라이터 · 화성 중심 작곡', '악기 중심 작곡', '내 노래를 직접 쓰고 싶은 분', '화성을 이해하며 곡을 만들고 싶은 분'],
             '싱어송라이터 · 화성 중심 작곡과 악기 중심 작곡, 두 방향 모두 수강할 수 있어요. 좋아하는 음악과 목표에 맞춰 상담 때 방향을 정합니다.', ''),
            ('02', 'SINGER-SONGWRITER EXAM', '싱어송라이터 작곡 입시', '함께 수강하는 수업',
             ['보컬 1:1 레슨', '송라이팅', '화성학', '주기적인 모의고사와 피드백'],
             '보컬과 송라이팅, 화성학을 함께 수강하며 싱어송라이터 작곡 입시를 준비합니다. ' + EXAM_LINE, EXAM_MORE),
            ('03', 'PIANO COMPOSITION EXAM', '피아노 작곡 입시', '함께 수강하는 수업',
             ['재즈 피아노 1:1 레슨 — 전공 수준까지 강화', '자신만의 곡을 써서 시험을 볼 수 있도록 티칭', '미디 작곡', '주기적인 모의고사와 피드백'],
             '상위권 대학교는 보통 재즈 피아노 전공에 가까운 연주 실력을 기준으로 봅니다. 그래서 피아노 수업을 강화하고, 그 위에 자신만의 곡을 써서 시험을 볼 수 있도록 가르쳐요. 요즘은 피아노 작곡 전공이라도 미디 작곡이 필수라, 미디도 함께 배웁니다.', EXAM_MORE)],
        why_teach='앨범 작곡 · 편곡과 공연 현장에서 활동해 온 작곡 강사진이 가르쳐요.',
        why_img=('images/공간/피아노_02.jpg', 1000, 1.25, (0.4, 0.7)), why_alt='에녹실용음악학원 작곡 레슨실 피아노',
        step2=('DIRECTION', '방향 찾기', '싱어송라이터 · 화성 중심인지, 악기 중심인지. 지금의 경험과 목표를 함께 살펴봐요.'),
        step_llm='방향 찾기(싱어송라이터 · 화성 중심 / 악기 중심, 경험과 목표)',
        proc_h2='나의 곡을<br>써 내려가는 과정.',
        fac_body='앨범 · 공연 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 작곡 강사진입니다.',
        stage=None, story=None, studio=None,
        spaces=[('images/공간/작곡실_01.jpg', 'comp', '작곡실', (0.5, 0.6)),
                ('images/공간/피아노_01.jpg', 'piano', '피아노', (0.4, 0.5)),
                ('images/공간/미디룸_01.jpg', 'midi', '미디 작업실', (0.5, 0.5)),
                ('images/공간/보컬부스_01.jpg', 'vocal', '보컬 레슨실', (0.4, 0.5)),
                ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))],
        end='당신의 이야기도<br>한 곡이 될 수 있습니다.',
        local_tail='싱어송라이터 · 화성 중심 작곡과 악기 중심 작곡, 작곡 입시까지 준비합니다.',
        faq=[('작곡을 한 번도 해 본 적 없는데 괜찮을까요?', '괜찮습니다. 1:1 레슨이라 지금 내 실력에서, 내 속도로 시작해요.'),
             ('처음인데 모든 수업을 듣기엔 부담돼요.', '한 과목만 먼저 수강해도 괜찮습니다. 차차 나에게 맞는 방향을 알아 가며 시작하면 돼요.'),
             ('싱어송라이터 작곡과 악기 중심 작곡, 둘 다 배울 수 있나요?', '네, 둘 다 수강할 수 있습니다. 상담 때 좋아하는 음악과 목표를 듣고 방향을 함께 정해요.'),
             ('미디 작곡과는 무엇이 다른가요?', '싱어송라이터 작곡과 피아노 작곡은 노래와 연주로 곡을 쓰는 데 무게를 둡니다. 미디 작곡은 미디 프로그램으로 곡을 완성하는 과정이라, 입시에서도 따로 준비해요.'),
             ('싱어송라이터 작곡 입시는 어떻게 준비하나요?', '보컬 1:1 레슨과 송라이팅, 화성학을 함께 수강하며 준비합니다. ' + EXAM_LINE),
             ('피아노 작곡 입시는 어떻게 준비하나요?', '상위권 대학교는 보통 재즈 피아노 전공에 가까운 연주 실력을 기준으로 봅니다. 그래서 재즈 피아노 수업을 강화하고, 자신만의 곡을 써서 시험을 볼 수 있도록 가르쳐요. 요즘은 피아노 작곡 전공도 미디 작곡이 필수라, 미디도 함께 배웁니다.')],
        llm_target='처음 곡을 써 보는 취미생부터 전문 과정, 실용음악과 싱어송라이터 작곡 · 피아노 작곡 입시생까지. 싱어송라이터 · 화성 중심 작곡과 악기 중심 작곡 모두 수강 가능. 한 과목부터 시작 가능. 모든 수업은 1:1 개인 레슨',
        llm_link='시흥 작곡학원 페이지. 싱어송라이터 · 화성 중심 작곡, 악기 중심 작곡, 싱어송라이터 작곡 입시(보컬 + 송라이팅 + 화성학), 피아노 작곡 입시(재즈 피아노 강화 + 자작곡 + 미디), 자주 묻는 질문',
    ),
]


def wimg(src, name, w, ratio=None, focus=(0.5, 0.5), zoom=1.0):
    """사진을 WebP로 줄여 dist/img/에 저장하고 과목 페이지 기준 경로를 돌려준다."""
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, src))).convert('RGB')
    if zoom > 1:
        W, H = im.size; cw, ch = W / zoom, H / zoom
        x0 = min(max(W * focus[0] - cw / 2, 0), W - cw); y0 = min(max(H * focus[1] - ch / 2, 0), H - ch)
        im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch)))
    if ratio:
        im = ImageOps.fit(im, (w, int(w * ratio)), method=Image.LANCZOS, centering=focus)
    else:
        im.thumbnail((w, w * 3), Image.LANCZOS)
    out = f'img/{name}.webp'
    im.save(os.path.join(DIST, out), 'WEBP', quality=78, method=6)
    return '../' + out, im.size


def v_label(no, en):
    return f'<p class="v-k"><span>{no}</span>{en}</p>'


def _stage(st):
    return '1단계 합격' if st == '1단계 합격' else ('최종 합격' if st == '최종 합격' else '합격')


def landing_results(major):
    majors = (major,) if isinstance(major, str) else major
    rows = [(y['year'], i) for y in _AR['years'] for i in y['items'] if any(m in i['major'] for m in majors)]
    keys, used = [], set()
    for full, short in KEY_FULL:
        hits = [(yr, i) for yr, i in rows if i['school'].startswith(full)]
        if not hits:
            continue
        used.update(i['school'] for _, i in hits)
        by = {}
        for yr, i in hits:
            by.setdefault(_stage(i['stage']), set()).add(yr)
        keys.append((short, ' · '.join(f"{st} {', '.join(sorted(by[st]))}" for st in ('최종 합격', '합격', '1단계 합격') if st in by)))
    others = []
    for _, i in rows:
        s = i['school'][:-2] if i['school'].endswith('대학교') else i['school']
        if i['school'] not in used and s not in others:
            others.append(s)
    return keys, others, sorted({yr for yr, _ in rows})


V_CSS = """
.wrap{max-width:none}
.v-hero{position:relative;min-height:calc(100svh - 106px);background:#0E0E0E;color:var(--iv);overflow:hidden;display:flex;align-items:flex-end}
.v-hero .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:54% 0;filter:brightness(.8) saturate(.9)}
.v-hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 25%,rgba(0,0,0,.5) 55%,rgba(0,0,0,.92))}
.v-hero .in{position:relative;z-index:2;padding:120px 20px 96px;width:100%}
.v-hero .kick{font-family:var(--mono);font-size:11px;letter-spacing:.24em;color:#d8d2c7}
.v-hero h1{font-size:14px;font-weight:600;letter-spacing:.01em;margin-top:10px;color:#e9e4da}
.v-hero .disp{font-size:clamp(40px,11.5vw,92px);font-weight:700;letter-spacing:-.045em;line-height:1.08;margin:18px 0 16px}
.v-hero .sub{font-size:15px;line-height:1.7;color:#d8d2c7;font-weight:300}
.v-hero .btns{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:26px;max-width:420px}
.v-hero .btns a{display:flex;align-items:center;justify-content:center;height:52px;border:1px solid rgba(241,237,228,.7);text-decoration:none;font-weight:700;font-size:15px;color:var(--iv)}
.v-hero .btns a.pri{background:var(--iv);color:#111;border-color:var(--iv)}
.v-hero .foot{display:flex;justify-content:space-between;gap:12px;margin-top:34px;padding-top:12px;border-top:1px solid rgba(241,237,228,.35);font-family:var(--mono);font-size:10px;letter-spacing:.18em;color:#bdb6aa}
.v-hero .foot b{font-weight:400;color:var(--iv)}
.v-sec{padding:64px 20px;border-bottom:1px solid var(--ln);background:var(--iv)}
.v-sec.dark{background:var(--bk);color:var(--iv);border-color:#222}
.v-k{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--gy);padding-bottom:12px;border-bottom:1px solid currentColor;margin-bottom:30px}
.v-k span{color:var(--bk);margin-right:10px}.dark .v-k span{color:var(--iv)}
.v-sec h2{font-size:28px;line-height:1.32;letter-spacing:-.03em;font-weight:700}
.v-disp{font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-weight:700;font-size:clamp(40px,12vw,112px);letter-spacing:-.045em;line-height:.9;margin-bottom:22px}
.v-eye{font-size:13px;color:var(--gy);margin-bottom:12px}
.v-eye2{font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--gy);margin-top:12px}
.v-body{font-size:16px;line-height:1.85;color:#3d3a35;font-weight:300;margin-top:18px;max-width:640px}
.v-state{margin-top:44px;padding-top:22px;border-top:1px solid var(--bk)}
.v-state .en{font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-weight:700;font-size:clamp(34px,10vw,84px);letter-spacing:-.04em;line-height:.95}
.v-state .ko{margin-top:16px;font-size:16px;font-weight:600}.v-state .ko span{display:block;margin-top:4px;font-family:var(--mono);font-size:11px;font-weight:400;color:var(--gy);letter-spacing:.06em}
.v-prog{margin-top:34px;border-top:1px solid var(--bk)}
.v-prog article{display:grid;grid-template-columns:46px 1fr;padding:28px 0;border-bottom:1px solid var(--ln)}
.v-prog .no{font-family:var(--mono);font-size:12px;color:var(--gy)}
.v-prog .en{font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--gy)}
.v-prog h3{font-size:22px;letter-spacing:-.02em;margin:6px 0 10px}
.v-prog .d{font-size:15px;line-height:1.75;color:#3d3a35;font-weight:300}
.v-prog .lh,.lh{font-family:var(--mono);font-size:10px;letter-spacing:.18em;color:var(--gy);margin-top:16px}
.v-prog ul{margin-top:8px;list-style:none}
.v-prog li{font-size:14px;padding:7px 0;border-bottom:1px solid #e2dccf}.v-prog li:before{content:"— ";color:var(--gy)}
.v-more{margin-top:18px;display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600}.v-more a{text-decoration:none;border-bottom:1px solid currentColor}
.v-why{margin-top:30px}
.v-cmp{margin-top:30px;border-top:1px solid var(--bk);font-size:14px;line-height:1.6}
.v-cmp>div{display:grid;grid-template-columns:76px 1fr 1fr;gap:12px;padding:14px 0;border-bottom:1px solid var(--ln)}
.v-cmp>div span:first-child{font-size:12px;letter-spacing:0;color:var(--gy);padding-top:2px}
.v-cmp>div span{color:#3d3a35;font-weight:300}.v-cmp>div span:nth-child(2){color:var(--bk);font-weight:500}
.v-cmp .h span{font-size:12px!important;letter-spacing:0;color:var(--gy)!important;font-weight:400!important}
.v-why.v-real h3{font-family:inherit;font-size:16px;letter-spacing:0;font-weight:700}
.v-note2{border-left:2px solid var(--bk);padding-left:14px;margin-top:28px}
.v-why figure img{width:100%;height:auto;filter:saturate(.8)}
.v-why ol{list-style:none;margin-top:8px}
.v-why li{display:grid;grid-template-columns:40px 1fr;padding:20px 0;border-bottom:1px solid var(--ln)}
.v-why li span{font-family:var(--mono);font-size:12px;color:var(--gy);grid-row:span 2}
.v-why h3{font-family:var(--mono);font-size:13px;letter-spacing:.12em}
.v-why li p{margin-top:6px;font-size:15px;line-height:1.7;color:#3d3a35;font-weight:300}
.v-steps{list-style:none;margin-top:34px;border-top:1px solid #444}
.v-steps li{display:grid;grid-template-columns:46px 1fr;padding:22px 0;border-bottom:1px solid #2c2c2c}
.v-steps span{font-family:var(--mono);font-size:12px;color:#888;grid-row:span 3}
.v-steps .en{font-family:var(--mono);font-size:11px;letter-spacing:.18em;color:#9a958c}
.v-steps h3{font-size:20px;margin:4px 0 6px;letter-spacing:-.02em}
.v-steps p:last-child{font-size:15px;line-height:1.7;color:#cfc9be;font-weight:300}
.v-stage{margin-top:30px}.v-stage img{width:100%;height:auto;filter:saturate(.85)}.v-stage figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy);padding-top:8px}
.v-ts{display:grid;grid-template-columns:1fr 1fr;gap:28px 14px;margin-top:34px}
.v-t img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.85)}
.v-subj{margin-top:12px;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy);display:flex;align-items:center;gap:6px}
.v-subj i{width:6px;height:6px;border-radius:50%;background:var(--lime);display:inline-block}
.v-t h3 .en{display:block;font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-size:18px;letter-spacing:-.02em;margin-top:6px}
.v-t h3 .ko{display:block;font-size:13px;font-weight:400;letter-spacing:.3em;color:#55524d;margin-top:2px}
.v-t ul{list-style:none;margin-top:10px;border-top:1px solid var(--ln)}
.v-t li{font-size:12px;line-height:1.55;padding:6px 0;border-bottom:1px solid #e2dccf;color:#3d3a35}
.v-story{display:grid;gap:30px;margin-top:30px}
.v-res{list-style:none;margin-top:10px;border-top:1px solid var(--bk)}
.v-res li{display:flex;justify-content:space-between;gap:12px;padding:14px 0;border-bottom:1px solid var(--ln);align-items:baseline}
.v-res b{font-size:18px;letter-spacing:-.02em}.v-res span{font-family:var(--mono);font-size:11px;color:#55524d;text-align:right;letter-spacing:.04em}
.v-oth{margin-top:14px;font-size:13px;line-height:1.7;color:#55524d}
.v-note{margin-top:8px;font-size:12px;color:var(--gy);line-height:1.6}
.v-sil img{width:100%;height:auto;filter:saturate(.8)}
.v-grp{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:28px}.v-grp img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.8)}.v-grp p{grid-column:1/-1;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy)}
.v-std{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:36px}.v-std img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;filter:saturate(.8)}
.v-cap{margin-top:8px;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy)}
.v-gal{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:30px}
.v-gal figure:first-child{grid-column:1/-1}
.v-gal img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.85)}
.v-gal figure:first-child img{aspect-ratio:4/3}
.v-gal figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy);padding:8px 0 4px}
.v-info{margin-top:30px;border-top:1px solid var(--bk);display:grid;grid-template-columns:90px 1fr}
.v-info dt,.v-info dd{padding:16px 0;border-bottom:1px solid var(--ln)}
.v-info dt{font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--gy)}
.v-info dd{font-size:15px;line-height:1.7}.v-info dd small{display:block;margin-top:6px;font-size:13px;color:#55524d}.v-info dd a{text-decoration:none;font-weight:700}
.v-go{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:24px}
.v-go a{display:flex;flex-direction:column;align-items:center;justify-content:center;height:60px;border:1px solid var(--bk);text-decoration:none;font-weight:700;font-size:15px}
.v-go a small{font-size:10px;font-weight:400;opacity:.6;margin-top:2px}
.v-go a.pri{background:var(--bk);color:var(--iv)}
.v-end{background:var(--bk);color:var(--iv);padding:90px 20px 110px;text-align:left}
.v-end .t{font-size:clamp(30px,8.4vw,64px);font-weight:700;letter-spacing:-.04em;line-height:1.22}
.v-end .n{margin-top:26px;font-family:var(--mono);font-size:11px;letter-spacing:.24em;color:#9a958c}
.v-end .b{display:inline-flex;align-items:center;margin-top:30px;height:58px;padding:0 26px;background:var(--lime);color:#111;font-weight:700;font-size:16px;text-decoration:none}
footer{padding-bottom:110px}
@media (min-width:900px){
 .v-hero .in{padding:0 56px 96px;max-width:1240px;margin:0 auto}
 .v-hero .bg{object-position:50% 20%}
 .v-hero:after{background:linear-gradient(90deg,rgba(0,0,0,.85),rgba(0,0,0,.55) 40%,rgba(0,0,0,0) 70%)}
 .v-sec{padding:120px 56px}.v-sec>*{max-width:1128px;margin-left:auto;margin-right:auto}
 .v-sec h2{font-size:40px}
 .v-prog article{grid-template-columns:120px 1fr}.v-prog article>div{display:grid;grid-template-columns:1fr 1fr;column-gap:56px}
 .v-prog article .en,.v-prog article h3,.v-prog article .d{grid-column:1}.v-prog article .lh,.v-prog article ul,.v-prog article .v-more{grid-column:2}
 .v-prog article .lh{grid-row:1;margin-top:0}.v-prog article ul{grid-row:2/span 3}
 .v-why{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
 .v-steps{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #444}
 .v-steps li{grid-template-columns:1fr;padding:26px 24px 26px 0;border-bottom:0;border-right:1px solid #2c2c2c;margin-right:24px}
 .v-steps li:last-child{border-right:0}.v-steps span{grid-row:auto;margin-bottom:28px}
 .v-ts{grid-template-columns:repeat(5,1fr);gap:20px}
 .v-std{grid-template-columns:repeat(4,1fr);gap:12px}.v-grp{grid-column:1/-1;grid-template-columns:1fr 1fr 2fr}.v-grp p{grid-column:auto;align-self:end}
 .v-story{grid-template-columns:1.2fr 1fr;gap:56px}
 .rvs{display:grid;grid-template-columns:repeat(3,1fr);column-gap:40px}
 .v-gal{grid-template-columns:repeat(4,1fr);gap:12px}.v-gal figure:first-child{grid-column:span 2;grid-row:span 2}.v-gal figure:first-child img{aspect-ratio:auto;height:100%}
 .v-info{max-width:760px}.v-go{grid-template-columns:repeat(4,1fr);max-width:1128px}
 .v-end{padding:150px 56px 160px}.v-end>*{max-width:1128px;margin-left:auto;margin-right:auto;display:block}.v-end .b{display:inline-flex;margin-left:calc((100% - 1128px)/2)}
}
@media (min-width:900px) and (max-width:1240px){.v-end .b{margin-left:0}}

.mg{background:var(--iv);color:#111;border-bottom:1px solid #111}
.mg-bar{display:flex;justify-content:space-between;padding:10px 20px;background:#111;color:var(--iv);font-family:var(--mono);font-size:10px;letter-spacing:.22em}
.mg-grid{padding:26px 20px 0}
.mg-crumb{font-family:var(--mono);font-size:10px;letter-spacing:.16em;color:var(--gy)}.mg-crumb a{text-decoration:none}
.mg-en{font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-weight:700;font-size:min(21vw,150px);letter-spacing:-.055em;line-height:.85;margin:18px 0 6px}
.mg h1{font-family:var(--mono);font-size:11px;font-weight:400;letter-spacing:.06em;color:#55524d;padding-bottom:18px;border-bottom:1px solid #111}
.mg-title{font-size:30px;font-weight:700;letter-spacing:-.035em;line-height:1.25;margin-top:22px}
.mg-lead{font-size:15px;font-weight:300;line-height:1.7;color:#3d3a35;margin-top:10px}
.mg-spec{display:grid;grid-template-columns:64px 1fr;margin-top:24px;border-top:1px solid #111}
.mg-spec dt,.mg-spec dd{padding:10px 0;border-bottom:1px solid var(--ln);font-size:14px}
.mg-spec dt{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--gy);padding-top:12px}
.mg-btn{display:grid;grid-template-columns:1.3fr 1fr;gap:8px;margin-top:20px}
.mg-btn a{display:flex;align-items:center;justify-content:center;height:52px;border:1px solid #111;font-weight:700;font-size:15px;text-decoration:none}
.mg-btn a.pri{background:#111;color:var(--iv)}
.mg-ph{margin:24px 0 0}
.mg-ph img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.85)}
.mg-ph figcaption{display:flex;gap:12px;padding:8px 0 0;font-family:var(--mono);font-size:10px;letter-spacing:.14em;color:var(--gy)}
.mg-ph figcaption span{color:#111}
.mg-toc{list-style:none;display:grid;grid-template-columns:1fr 1fr;margin:28px 20px 0;border-top:1px solid #111}
.mg-toc li{border-bottom:1px solid var(--ln)}.mg-toc li:nth-child(odd){border-right:1px solid var(--ln)}
.mg-toc a{display:block;padding:12px 10px;font-size:14px;text-decoration:none}.mg-toc li:nth-child(odd) a{padding-left:0}
.mg-toc span{font-family:var(--mono);font-size:10px;color:var(--gy);margin-right:8px}
@media (min-width:900px){
 .mg-bar{padding:10px 56px}
 .mg-grid{display:grid;grid-template-columns:1fr 1fr;grid-template-areas:"a p" "b p";column-gap:64px;padding:48px 56px 0;max-width:1240px;margin:0 auto;align-items:start}
 .mg-a{grid-area:a}.mg-b{grid-area:b}.mg-ph{grid-area:p;margin:0}
 .mg-en{font-size:150px}.mg-title{font-size:44px}
 .mg-toc{grid-template-columns:repeat(8,1fr);max-width:1128px;margin:48px auto 0}
 .mg-toc li{border-right:1px solid var(--ln)}.mg-toc li:last-child{border-right:0}.mg-toc a,.mg-toc li:nth-child(odd) a{padding:14px 12px}
}
/* 상세페이지 A안 + 입체감 (2026-12-14): 흰 바탕 · 여백 · 겹친 사진 · 고스트 영문 · 스크롤/마우스 시차 */
body{background:#fff}
header{background:rgba(255,255,255,.92)!important;border-bottom:1px solid #eee!important;font-family:P,sans-serif!important;letter-spacing:.01em!important;font-size:13px!important;font-weight:600}
.hx{background:#fff;color:#111;overflow:hidden}
.hx-in{padding:28px 20px 0}
.hx-crumb{font-size:12px;color:#9a9a9a;display:flex;gap:6px}.hx-crumb a{text-decoration:none}
.hx-tag{font-size:13px;font-weight:500;color:#8A8A8A;margin-top:22px}
.hx-title{font-size:40px;font-weight:300;letter-spacing:-.045em;line-height:1.18;margin:12px 0 18px}
.hx-title b{font-weight:700}
.hx-lead{font-size:15px;line-height:1.75;color:#55524d;max-width:440px}
.hx-cta{display:flex;gap:22px;margin-top:24px;font-size:15px;font-weight:600}
.hx-cta a{text-decoration:none;border-bottom:1.5px solid #111;padding-bottom:3px}
.hx-cta a.g{color:#8A8A8A;border-color:#d6d6d6}
.hx-facts{display:flex;flex-wrap:wrap;gap:18px 28px;margin-top:30px}
.vfaq{margin-top:28px;border-top:1px solid #111}
.vfaq details{border-bottom:1px solid #e6e2da;padding:18px 0}
.vfaq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;font-size:16px;font-weight:600;letter-spacing:-.02em}
.vfaq summary::-webkit-details-marker{display:none}
.vfaq summary:after{content:'+';font-weight:300;font-size:22px;line-height:1;color:#8A8A8A}
.vfaq details[open] summary:after{content:'−'}
.vfaq p{margin-top:10px;font-size:15px;line-height:1.75;color:#55524d;max-width:720px}
.hx-facts dt{font-size:11px;color:#9a9a9a}.hx-facts dd{font-size:14px;font-weight:600;margin-top:3px}
.hx-vis{position:relative;margin:40px 0 0;padding:0 0 70px 0;perspective:1200px}
.hx-ghost{position:absolute;left:-6px;top:-34px;font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-weight:700;font-size:28vw;letter-spacing:-.06em;line-height:1;color:#F2F0EC;z-index:0;white-space:nowrap;pointer-events:none}
.hx-main{position:relative;z-index:1;width:82%;margin-left:auto;aspect-ratio:4/5;overflow:hidden;box-shadow:0 40px 80px -30px rgba(0,0,0,.35);will-change:transform;transition:transform .2s ease-out}
.hx-main img{width:100%;height:100%;object-fit:cover;filter:saturate(.9)}
.hx-sub{position:absolute;z-index:2;left:0;bottom:0;width:44%;aspect-ratio:4/5;overflow:hidden;border:6px solid #fff;box-shadow:0 30px 60px -20px rgba(0,0,0,.4);will-change:transform;transition:transform .2s ease-out}
.hx-sub img{width:100%;height:100%;object-fit:cover}
.hx-toc{display:flex;gap:20px;overflow-x:auto;padding:22px 20px;margin-top:10px;border-top:1px solid #eee;font-size:13px;color:#55524d;scrollbar-width:none;white-space:nowrap}
.hx-toc a{text-decoration:none}.hx-toc a:hover{color:#111}
.hx .fade{opacity:0;transform:translateY(16px);animation:hxup .9s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes hxup{to{opacity:1;transform:none}}
.v-sec{background:#fff!important}.v-sec.dark{background:#111!important}
.v-k{font-family:P,sans-serif!important;letter-spacing:.04em!important;border-bottom:0!important;padding-bottom:0!important;font-size:12px!important}
.v-disp{color:#111}
@media (min-width:900px){
 .hx-in{display:grid;grid-template-columns:1fr 1.05fr;gap:72px;align-items:center;max-width:1320px;margin:0 auto;padding:70px 64px 30px}
 .hx-title{font-size:68px}
 .hx-vis{margin:0;padding:40px 0 90px}
 .hx-ghost{font-size:220px;top:-10px;left:-40px}
 .hx-sub{width:40%;left:-30px}
 .hx-toc{justify-content:center;gap:36px;padding:26px 64px}
}
@media (prefers-reduced-motion:reduce){.hx-main,.hx-sub{transition:none}}
"""


HX_JS = "<script>(()=>{const m=document.querySelector('.hx-main'),s=document.querySelector('.hx-sub');if(!m||matchMedia('(prefers-reduced-motion: reduce)').matches)return;let mx=0,my=0;const f=()=>{const y=scrollY;m.style.transform=`translateY(${y*0.06}px) rotateY(${mx*4}deg) rotateX(${-my*4}deg)`;s.style.transform=`translateY(${-y*0.12}px) translateX(${mx*10}px)`};addEventListener('scroll',f,{passive:true});addEventListener('mousemove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5;f()});f()})();</script>"  # 사진 시차 (스크롤 · 마우스)


def build_landing(P):
    pre, ko, en, slug = P['pre'], P['ko'], P['en'], P['slug']
    url = (SITE_URL + slug + '/') if SITE_URL else ''
    TS = [t for t in T if (any(k in t['subject'] for k in P['subj_any']) if P.get('subj_any') else P['subj'] in t['subject'] if P.get('subj_in') else t['subject'].startswith(P['subj']))]
    RV = [r for r in REVS if P.get('rv', ko) in r['subject']]
    keys, others, years = landing_results(P['major'])
    hs, hw, hr, hf = P['hero']
    HERO_, HERO_SZ = wimg(hs, f'{pre}-hero', hw, hr, focus=hf)
    WS, WW, WR, WF = P['why_img']
    WHY_, WHY_SZ = wimg(WS, f'{pre}-why', WW, WR, focus=WF)
    story_html = '<div></div>'
    if P['story']:
        STORY_, STORY_SZ = wimg(P['story'][0], f'{pre}-story', 900, 1.25, focus=P['story'][1])
        story_html = f'<div><figure class="v-sil"><img src="{STORY_}" alt="{P["story"][2]}" loading="lazy" width="{STORY_SZ[0]}" height="{STORY_SZ[1]}"></figure></div>'
    GROUP_ = [wimg(f'images/학생/단체수업_0{i}.jpg', f'{pre}-group{i}', 600, 1.25, focus=(0.5, 0.55))[0] for i in (1, 2)]
    WHY = [WHY_COMMON[0], ('PROFESSIONAL TEACHERS', P['why_teach']), WHY_COMMON[2], WHY_COMMON[3]]
    STEPS = [('CONSULTATION', '상담', '배우려는 이유와 목표를 확인합니다. 체험수업은 네이버 플레이스에서 예약할 수 있어요.'), P['step2'],
             ('PERSONAL LESSON', '1:1 레슨', '수준과 목표에 맞춘 1:1 수업.'),
             ('FEEDBACK', '피드백', '수업 결과와 개선 방향을 함께 확인하고, 다음 목표를 정합니다.')]

    def teacher_(t):
        src, _ = wimg(t['photo'], f'{pre}-t-' + t['id'], 640, 1.25, focus=tuple(t.get('focus', (0.5, 0.35))), zoom=t.get('zoom', 1.0))
        return f'''<article class="v-t">
<img src="{src}" alt="{e(t['nameKo'])} {ko} 강사 · 에녹실용음악학원 시흥점" loading="lazy" width="640" height="800">
<p class="v-subj"><i></i>{e(t['subject'])}</p>
<h3><span class="en">{e(t['nameEn'])}</span><span class="ko">{e(t['nameKo'])}</span></h3>
<ul>{''.join(f'<li>{e(c)}</li>' for c in t['career'])}</ul>
</article>'''

    stage_html = ''
    if P['stage']:
        SG, SG_SZ = wimg(P['stage'][0], f'{pre}-stage-teacher', 1055)
        stage_html = f'<figure class="v-stage"><img src="{SG}" alt="{P["stage"][1]}" loading="lazy" width="{SG_SZ[0]}" height="{SG_SZ[1]}"><figcaption>ON STAGE · 무대 위 강사진</figcaption></figure>\n'
    studio_html = ''
    if P['studio']:
        ids, cap, alt = P['studio']
        srcs = [wimg(f'images/학생/스튜디오보컬_0{i}.jpg', f'{pre}-studio{i}', 600, 1.0, focus=(0.4, 0.55))[0] for i in ids]
        studio_html = f'''<div class="v-std">{''.join(f'<figure><img src="{s}" alt="{alt}" loading="lazy" width="600" height="600"></figure>' for s in srcs)}</div>
<p class="v-cap">{cap}</p>
'''
    rv_html = (f'''<p class="lh" style="margin-top:44px">{ko} 수강생 후기 · 네이버 플레이스</p>
<div class="rvs">{''.join(rev_card(r) for r in RV)}</div>
''') if RV else ''
    res_html = (f'''<div><p class="lh">{P.get('res_label', ko)} 전공 합격 · {years[0]}–{years[-1]}</p>
<ul class="v-res">{''.join(f'<li><b>{e(s)}</b><span>{e(t)}</span></li>' for s, t in keys)}</ul>
{('<p class="v-oth">' + ('그 밖에 ' if keys else '') + e(' · '.join(others)) + '</p>') if others else ''}
<p class="v-note">학원이 게시한 합격자 명단에서 {P.get('res_label', ko)} 전공만 옮겼습니다. 1단계 합격과 최종 합격을 나눠 적었어요.</p>
<p class="v-more"><a href="../results/">연도별 합격자 명단 →</a></p></div>''') if years else '<div></div>'

    no = f"{[x['slug'] for x in LANDINGS].index(slug) + 1:02d}"
    finals = [k for k, t in keys if '최종 합격' in t][:2] or [k for k, _ in keys][:2]
    spec = [('대상', '입문 · 성인 취미 · 실용음악과 입시 · 전문'), ('수업', '1:1 개인 레슨'), ('함께', '합주 · 화성학 · 미디작곡 단체 수업'),
            ('연습실', '25개 · 수강생 매일 1시간 무료 / 프리미엄 개인 연습실 4곳'), ('녹음', 'THE ENOCH STUDIO'), ('강사', f'{ko} 강사 {len(TS)}명' if len(TS) > 1 else f"{TS[0]['nameKo']} 선생님")]
    if finals:
        spec.append(('합격', ' · '.join(finals) + (' 최종 합격' if any('최종 합격' in t for _, t in keys) else ' 합격') + ' 외'))
    spec.append(('위치', '대야역 도보 10–15분 · 호정빌딩 2층'))
    R_ = P.get('real')
    real_html = ''
    if R_:
        RI, RI_SZ = wimg(R_['img'][0], f'{pre}-real', 1000, 1.25, focus=R_['img'][1])
        real_html = f'''<section class="v-sec" id="real">
{v_label('03', 'REAL ' + en)}
<p class="v-disp">REAL<br>{en}</p>
<h2>{R_['h2']}</h2>
{''.join(f'<p class="v-body">{x}</p>' for x in R_['intro'])}
<div class="v-cmp" role="table" aria-label="리얼 드럼과 전자드럼 비교"><div class="h" role="row"><span role="columnheader"></span><span role="columnheader">리얼 드럼</span><span role="columnheader">전자드럼</span></div>{''.join(f'<div role="row"><span role="rowheader">{k}</span><span role="cell">{a}</span><span role="cell">{b}</span></div>' for k, a, b in R_['cmp'])}</div>
<div class="v-why v-real"><figure><img src="{RI}" alt="{R_['img'][2]}" loading="lazy" width="{RI_SZ[0]}" height="{RI_SZ[1]}"></figure>
<ol>{''.join(f'<li><span>0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(R_['why']))}</ol></div>
<p class="v-body v-note2">{R_['note']}</p>
</section>'''
    toc = [('intro', '소개'), ('program', '과정'), ('why', '수업 방식'), *([('real', '리얼 ' + ko)] if P.get('real') else []), ('process', '수업 과정'), ('faculty', '강사진'), ('story', '후기 · 합격'), ('facility', '시설'), ('faq', '자주 묻는 질문'), ('location', '오시는 길')]
    _fq = list(P['faq'])
    _ix = next((i for i, (q, _) in enumerate(_fq) if '입시' in q), None)
    if _ix is not None:
        _fq.insert(_ix + 1, FAQ_LATE)
    _obj = ko + ('을' if (ord(ko[-1]) - 0xAC00) % 28 else '를')
    _local = (f'시흥에서 {_obj} 배울 수 있는 곳이 있나요?',
              f'에녹실용음악학원 시흥점에서 {_obj} 1:1로 배울 수 있습니다. 시흥 은행동, 대야역과 은계지구 가까이에 있는 경기 시흥시 은행로 157 호정빌딩 2층이에요. 대야역에서 걸어서 10–15분 거리입니다. '
              + P.get('local_tail', '취미 · 성인부터 실용음악과 입시까지 준비합니다.'))
    FAQS = [_local] + _fq + FAQ_COMMON
    t1, t2 = P['disp'].split('<br>')
    sp0 = P['spaces'][0]
    secs = f'''<section class="hx" id="top">
<div class="hx-in">
<div class="hx-txt">
<p class="hx-crumb"><a href="../">홈</a><span>/</span><a href="../lesson/">레슨</a><span>/</span>{ko}</p>
<h1 class="hx-tag">{P['h1']}</h1>
<p class="hx-title"><span>{t1}</span><br><b>{t2}</b></p>
<p class="hx-lead">{P['sub']}</p>
<div class="hx-cta"><a href="{e(BOOK)}" target="_blank" rel="noopener">체험수업 예약</a><a class="g" href="{e(C['kakao'])}" target="_blank" rel="noopener">{ko} 상담하기</a></div>
<dl class="hx-facts">{''.join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k, v in (('수업', '1:1 개인 레슨'), ('과정', '취미 · 성인 · 입시 · 전문'), ('체험수업', '네이버 예약')))}</dl>
</div>
<div class="hx-vis" aria-hidden="false">
<p class="hx-ghost" aria-hidden="true">{en}</p>
<figure class="hx-main" data-d="0.06"><img src="{HERO_}" alt="{P['hero_alt']}" width="{HERO_SZ[0]}" height="{HERO_SZ[1]}" fetchpriority="high" style="object-position:{P.get('ph_pos', '50% 50%')}"></figure>
<figure class="hx-sub" data-d="-0.12"><img src="../img/{pre}-s-{sp0[1]}.webp" alt="에녹실용음악학원 시흥점 {sp0[2]}" width="800" height="1000"></figure>
</div>
</div>
<nav class="hx-toc">{''.join(f'<a href="#{a_}">{t_}</a>' for a_, t_ in toc)}</nav>
</section><section class="v-sec" id="intro">
{v_label('01', 'INTRODUCTION')}
<p class="v-eye">시흥 은행동 · 은계 {ko}학원 ENOCH</p>
<h2>{P['intro_h2']}</h2>
{''.join(f'<p class="v-body">{x}</p>' + chr(10) for x in P['intro'])}<div class="v-state"><p class="en">ONE-ON-ONE<br>{en} LESSON</p><p class="ko">같은 곡도, 사람마다 다르게 가르칩니다.<span>The same song, taught differently to each person.</span></p></div>
</section><section class="v-sec" id="program">
{v_label('02', en + ' PROGRAM')}
<p class="v-disp">{P['prog_disp']}</p>
<h2>{P['prog_h2']}</h2>
<div class="v-prog">{''.join(f"""<article><p class="no">{no}</p><div><p class="en">{pen}</p><h3>{pko}</h3><p class="d">{d}</p><p class="lh">{lh}</p><ul>{''.join(f'<li>{e(x)}</li>' for x in li)}</ul>{more}</div></article>""" for no, pen, pko, lh, li, d, more in P['programs'])}</div>
</section><section class="v-sec" id="why">
{v_label('03', 'WHY ENOCH')}
<h2>좋은 수업은<br>디테일에서 시작됩니다.</h2>
<p class="v-eye2">ENOCH 1:1 {ko} 수업 방식</p>
<div class="v-why"><figure><img src="{WHY_}" alt="{P['why_alt']}" loading="lazy" width="{WHY_SZ[0]}" height="{WHY_SZ[1]}"></figure>
<ol>{''.join(f'<li><span>0{i + 1}</span><h3>{wen}</h3><p>{wko}</p></li>' for i, (wen, wko) in enumerate(WHY))}</ol></div>
<div class="v-grp">{''.join(f'<figure><img src="{s}" alt="에녹실용음악학원 단체 수업 장면" loading="lazy" width="600" height="750"></figure>' for s in GROUP_)}<p>단체 수업</p></div>
</section>{real_html}<section class="v-sec dark" id="process">
{v_label('04', en + ' LESSON PROCESS')}
<h2>{P['proc_h2']}</h2>
<ol class="v-steps">{''.join(f'<li><span>0{i + 1}</span><p class="en">{sen}</p><h3>{sko}</h3><p>{d}</p></li>' for i, (sen, sko, d) in enumerate(STEPS))}</ol>
</section><section class="v-sec" id="faculty">
{v_label('05', 'FACULTY')}
<p class="v-disp">MEET YOUR<br>{en} TEACHER</p>
<h2>전문 {ko} 강사진</h2>
<p class="v-body">{P['fac_body']}</p>
{stage_html}<div class="v-ts">{''.join(teacher_(t) for t in TS)}</div>
<p class="v-more"><a href="../teachers/">전체 강사진 보기 →</a></p>
</section><section class="v-sec" id="story">
{v_label('06', 'STUDENT STORY')}
<p class="v-disp">THEIR MUSIC<br>JOURNEY</p>
<h2>{ko} 수강생 후기와 합격</h2>
<div class="v-story">
{res_html}
{story_html}
</div>
{studio_html}{rv_html}<p class="v-more"><a href="../reviews/">전체 후기 보기 →</a></p>
</section><section class="v-sec" id="facility">
{v_label('07', 'FACILITY')}
<p class="v-disp">A SPACE TO<br>MAKE MUSIC</p>
<h2>{ko} 레슨 공간 및 시설</h2>
<p class="v-eye2">취미관 70평 · 입시관 130평 · 연습실 25개 · 프리미엄 개인 연습실 4곳 · 녹음 스튜디오</p>
<div class="v-gal">{''.join(f'<figure><img src="{wimg(s, pre + "-s-" + n, 800, 1.25, focus=f)[0]}" alt="에녹실용음악학원 시흥점 {c}" loading="lazy" width="800" height="1000"><figcaption>{c}</figcaption></figure>' for s, n, c, f in P['spaces'])}</div>
</section><section class="v-sec" id="faq">
{v_label('08', 'FAQ')}
<p class="v-disp">ASK<br>ANYTHING</p>
<h2>{ko} 레슨 자주 묻는 질문</h2>
<div class="vfaq">{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQS)}</div>
<p class="v-more"><a href="../lesson/#price">레슨비 보기 →</a></p>
</section><section class="v-sec" id="location">
{v_label('09', 'LOCATION & CONTACT')}
<p class="v-disp">YOUR MUSIC<br>STARTS HERE.</p>
<h2>시흥 {ko}학원 오시는 길</h2>
<dl class="v-info">
<dt>ADDRESS</dt><dd>{e(B['name'])}<br>{e(B['address'])}<small>{e(B['directions'])}</small></dd>
<dt>HOURS</dt><dd>평일 13:00–22:00<br>토요일 10:00–18:00<br>일요일 휴무</dd>
<dt>CALL</dt><dd><a href="{TEL}">{e(B['phone'].replace(' ', '-'))}</a></dd>
</dl>
<div class="v-go"><a class="pri" href="{e(BOOK)}" target="_blank" rel="noopener">체험수업 예약 <small>네이버 예약</small></a><a href="{e(C['naverMap'])}" target="_blank" rel="noopener">네이버 지도 <small>길 찾기</small></a><a href="{e(C['kakao'])}" target="_blank" rel="noopener">카카오톡 상담</a><a href="{e(C['naverTalk'])}" target="_blank" rel="noopener">네이버 톡톡</a></div>
</section><section class="v-end">
<p class="t">{P['end']}</p>
<p class="n">ENOCH MUSIC ACADEMY</p>
<a class="b" href="{e(C['kakao'])}" target="_blank" rel="noopener">{ko} 레슨 상담하기 →</a>
</section>'''

    school = {"@type": "MusicSchool", "@id": (SITE_URL or '') + '#school', "name": B['name'], "alternateName": [B['nameEn'], "에녹실용음악학원", "에녹 실용음악학원", "애녹실용음악학원", "ENOCH 실용음악학원"],
              "url": SITE_URL or None, "telephone": "+82-31-315-3666",
              "address": {"@type": "PostalAddress", "streetAddress": "은행로 157 호정빌딩 2층", "addressLocality": "시흥시", "addressRegion": "경기", "addressCountry": "KR"},
              "openingHoursSpecification": [
                  {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "13:00", "closes": "22:00"},
                  {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"}]}
    school['sameAs'] = [u for u in (C.get('naverMap'), C.get('tistory')) if u]
    school = {k: v for k, v in school.items() if v}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": P['title'], "description": P['desc'], "url": url or None, "about": {"@id": school['@id']}},
        school,
        *[{"@type": "Course", "name": f'{pko} ({pen.title()})', "description": d, "provider": {"@id": school['@id']},
           "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "onsite", "location": B['address']}} for _, pen, pko, _, _, d, _ in P['programs']],
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
            {"@type": "ListItem", "position": 2, "name": f"시흥 {ko}학원 · {ko} 레슨", "item": url or "./"}]}]}
    import re as _rn
    _cnt = iter(range(1, 99))
    secs = _rn.sub(r'<p class="v-k"><span>\d\d</span>', lambda m: f'<p class="v-k"><span>{next(_cnt):02d}</span>', secs)
    css = V_CSS.replace('object-position:54% 0;', f"object-position:{P['hero_pos'][0]};").replace(' .v-hero .bg{object-position:50% 20%}', f" .v-hero .bg{{object-position:{P['hero_pos'][1]}}}")
    html_ = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(P['title'])}</title>
<meta name="description" content="{e(P['desc'].replace('시흥 은행동', '시흥 은행동 · 은계', 1))}">
<meta name="keywords" content="{e(P['keywords'] + f', 은계{ko}학원, 은계 {ko}레슨, 은계실용음악학원, 대야역 {ko}학원')}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(P['title'])}">
<meta property="og:description" content="{e(P['desc'])}">
<meta property="og:image" content="{SITE_URL}{HERO_.replace('../', '')}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
{f'<link rel="canonical" href="{url}">' if url else ''}
<link rel="preload" as="image" href="{HERO_}" fetchpriority="high">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{SUB_CSS + REV_CSS + css + VT_CSS}</style>
</head>
<body>
<div class="wrap">
<header><a href="../">← ENOCH MUSIC ACADEMY</a><a href="#location">상담 →</a></header>
<main>
{secs}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>
{HX_JS}
</body>
</html>"""
    os.makedirs(os.path.join(DIST, slug), exist_ok=True)
    open(os.path.join(DIST, slug, 'index.html'), 'w', encoding='utf-8').write(html_)

    # llms.txt에 과목 요약
    lp = os.path.join(DIST, 'llms.txt')
    l = open(lp, encoding='utf-8').read()
    if f'## {ko} 레슨' not in l:
        tl = '\n'.join(f"- {t['nameKo']}({t['nameEn']}, {t['subject']}): " + ' / '.join(t['career'][:4]) for t in TS)
        pl = '\n'.join(f"- {pko} ({pen.title()}): {d} 내용: {', '.join(li)}" for _, pen, pko, _, li, d, _ in P['programs'])
        rl = '\n'.join(f'- {s}: {t}' for s, t in keys)
        vl = '\n'.join('- "' + (r['text'] if len(r['text']) < 160 else r['text'][:157] + '…') + '" — ' + ' · '.join(x for x in (r.get('author'), rev_meta(r)) if x) for r in RV)
        sec = f"""## {ko} 레슨 (시흥 {ko}학원 · 은행동 · 대야역)
- 페이지: [시흥 {ko}학원 · 1:1 {ko}레슨]({U}{slug}/)
- 대상: {P['llm_target']}
- 수업 과정: 상담(목적 · 목표 확인, 체험수업은 네이버 플레이스 예약) → {P['step_llm']} → 1:1 레슨 → 피드백과 다음 목표 설정
- 함께 들을 수 있는 수업: 합주 · 화성학 · 미디작곡 단체 수업. 연습실 25개 매일 1시간 무료, 프리미엄 개인 연습실 4곳, 녹음 스튜디오 THE ENOCH STUDIO

### {ko} 과정
{pl}

### {ko} 강사진
{tl}
"""
        if years:
            sec += f"\n### {ko} 전공 합격 ({years[0]}–{years[-1]}학년도, 학원 게시 명단 기준)\n{rl}\n" + (f"- 그 밖에: {', '.join(others)}\n" if others else '')
        sec += f"\n### {ko} 레슨 자주 묻는 질문\n" + '\n'.join(f'- Q. {q} A. {a}' for q, a in FAQS) + '\n'
        if P.get('real'):
            _R = P['real']
            sec += f"\n### 리얼 드럼으로 배우는 이유 (전자드럼과 차이)\n- " + ' '.join(_R['intro']) + '\n' + '\n'.join(f'- {k}: 리얼 드럼은 {a} / 전자드럼은 {b}' for k, a, b in _R['cmp']) + '\n' + '\n'.join(f'- {t}: {d}' for t, d in _R['why']) + f"\n- {_R['note']}\n"
        if RV:
            sec += f"\n### {ko} 수강생 후기 (네이버 플레이스)\n{vl}\n"
        l = l.replace('## 기본 정보', sec + '\n## 기본 정보', 1)
        import re as _re
        l = _re.sub(r'- \[[^\]]*\]\(' + _re.escape(f'{U}{slug}/') + r'\)\n', lambda _m: f"- [{ko} 레슨]({U}{slug}/): {P['llm_link']}\n", l, count=1)
        open(lp, 'w', encoding='utf-8').write(l)
    return len(TS), len(RV), len(keys)


for _P in LANDINGS:
    print('landing', _P['slug'], build_landing(_P))


# ── THE ENOCH STUDIO (녹음 스튜디오 · All in One 패키지, 2026-12-14 원장님 글) → dist/studio/ ──
def build_studio():
    url = (SITE_URL + 'studio/') if SITE_URL else ''
    M, MSZ = wimg('images/공간/녹음부스_01.jpg', 'st-main', 1200, 1.25, focus=(0.5, 0.4))
    SB, _ = wimg('images/공간/미디룸_01.jpg', 'st-sub', 800, 1.25, focus=(0.5, 0.5))
    title = '시흥 녹음실 · 음원 제작 | THE ENOCH STUDIO 레코딩 스튜디오 - ENOCH'
    desc = '시흥 은행동 · 은계 에녹실용음악학원의 자작곡 음원 녹음 · 발매용 전문 레코딩 스튜디오 THE ENOCH STUDIO. 음반 제작부터 저작권 · 실연자 협회 등록, 가수 · 작곡가 데뷔의 기회까지 잇는 THE ENOCH All in One 패키지.'
    steps = [('RECORDING', '음반 제작', '전문 레코딩 스튜디오 THE ENOCH STUDIO에서 녹음하고 음반을 만듭니다.'),
             ('COPYRIGHT', '저작권 협회 등록', '만든 곡을 저작권 협회에 등록할 수 있도록 이어 갑니다.'),
             ('PERFORMER', '실연자 협회 등록', '연주하고 노래한 사람으로서 실연자 협회 등록까지.'),
             ('DEBUT', '가수 · 작곡가 데뷔의 기회', '트레이닝에서 끝나지 않고, 가수와 작곡가로 데뷔할 기회를 드리고자 합니다.')]
    faqs = [('프로페셔널반은 무엇을 하나요?', '학원 안의 녹음 스튜디오 THE ENOCH STUDIO에서 앨범 작업과 보컬 녹음까지 하는 반입니다. 레슨에서 다듬은 노래와 곡을, 같은 학원 안에서 녹음하고 음원으로 만들 수 있어요. 자세한 내용은 방문 상담에서 안내해 드려요.'),
            ('THE ENOCH STUDIO는 무엇을 하는 곳인가요?', '자작곡 음원을 녹음하고 발매하기 위한 전문 레코딩 스튜디오입니다. 곡을 쓰는 데서 멈추지 않고, 내 곡을 음원으로 세상에 내놓기까지 이어 가요.'),
            ('음원을 처음 만들어 보는데 가능할까요?', '네. THE ENOCH All in One 패키지는 음원 제작을 하고 싶은데 어떻게 시작해야 할지 모르는 분을 위해 만들었습니다.'),
            ('저작권 · 실연자 협회 등록도 도와주나요?', '네. 음반 제작을 통해 저작권 협회와 실연자 협회 등록까지 이어 갈 수 있도록 돕습니다.'),
            ('녹음은 어디서 하나요?', '앨범 제작의 모든 과정은 전문 레코딩 스튜디오 THE ENOCH STUDIO에서 진행됩니다. SM엔터테인먼트 · 하이브 · 크래프톤의 건축 시공팀과 새롭게 기획한 공간이에요.'),
            ('시흥에 녹음실이 있나요?', '에녹실용음악학원 시흥점의 THE ENOCH STUDIO가 있습니다. 시흥 은행동, 대야역과 은계지구 가까이에 있는 경기 시흥시 은행로 157 호정빌딩 2층 에녹실용음악학원에서 상담해 드려요.'),
            ('상담은 어떻게 받나요?', '자세한 내용은 방문 예약 후 상담으로 더 원활하게 안내해 드려요. 네이버 톡톡 · 카카오톡 채널 · 전화(031 315 3666)로 예약할 수 있습니다.')]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": title, "description": desc, "url": url or None},
        {"@type": "Service", "name": "THE ENOCH All in One 패키지", "serviceType": "음반 · 음원 제작",
         "description": "음반 제작, 저작권 · 실연자 협회 등록, 가수 · 작곡가 데뷔의 기회. 녹음은 THE ENOCH STUDIO에서 진행.",
         "provider": {"@type": "MusicSchool", "name": B['name'], "telephone": "+82-31-315-3666", "url": SITE_URL or None}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
            {"@type": "ListItem", "position": 2, "name": "THE ENOCH STUDIO", "item": url or "./"}]}]}
    secs = f'''<section class="hx" id="top">
<div class="hx-in">
<div class="hx-txt">
<p class="hx-crumb"><a href="../">홈</a><span>/</span><a href="../space/">시설</a><span>/</span>STUDIO</p>
<h1 class="hx-tag">시흥 녹음실 · 음원 제작, THE ENOCH STUDIO</h1>
<p class="hx-title"><span>배우는 데서</span><br><b>끝나지 않도록.</b></p>
<p class="hx-lead">음악에 대한 꿈을 가진 누구나, 그 꿈을 펼칠 수 있도록. 트레이닝에서 끝나지 않고 음반 제작까지 이어 갑니다.</p>
<div class="hx-cta"><a href="#contact">방문 상담 예약</a><a class="g" href="#package">All in One 패키지</a></div>
<dl class="hx-facts"><div><dt>용도</dt><dd>자작곡 음원 녹음 · 발매</dd></div><div><dt>패키지</dt><dd>THE ENOCH All in One</dd></div><div><dt>상담</dt><dd>방문 예약</dd></div></dl>
</div>
<div class="hx-vis">
<p class="hx-ghost" aria-hidden="true">STUDIO</p>
<figure class="hx-main"><img src="{M}" alt="에녹실용음악학원 녹음 부스" width="{MSZ[0]}" height="{MSZ[1]}" fetchpriority="high"></figure>
<figure class="hx-sub"><img src="{SB}" alt="에녹실용음악학원 작업실" width="800" height="1000"></figure>
</div>
</div>
<nav class="hx-toc"><a href="#about">소개</a><a href="#package">All in One 패키지</a><a href="#studio">스튜디오</a><a href="#faq">자주 묻는 질문</a><a href="#contact">상담</a></nav>
</section><section class="v-sec" id="about">
{v_label('01', 'ABOUT')}
<p class="v-eye">시흥 은행동 · 은계 녹음실 THE ENOCH STUDIO</p>
<h2>꿈을 펼칠 수 있는<br>공간으로.</h2>
<p class="v-body">에녹은 음악에 대한 꿈을 가진 누구나 그 꿈을 펼칠 수 있는 공간이고자 합니다. 더 이상 트레이닝만 받고 끝나는 것이 아니라, 음반 제작을 통해 저작권 · 실연자 협회 등록과 가수 · 작곡가 데뷔의 기회를 드리고자 해요.</p>
</section><section class="v-sec dark" id="package">
{v_label('02', 'ALL IN ONE PACKAGE')}
<h2>THE ENOCH<br>All in One 패키지.</h2>
<p class="v-body" style="color:#cfc9be">음원 제작을 하고 싶은데, 어떻게 시작해야 할지 모르는 분들을 위해 만들었습니다.</p>
<ol class="v-steps">{''.join(f'<li><span>0{i + 1}</span><p class="en">{a}</p><h3>{b}</h3><p>{c}</p></li>' for i, (a, b, c) in enumerate(steps))}</ol>
</section><section class="v-sec" id="studio">
{v_label('03', 'THE ENOCH STUDIO')}
<p class="v-disp">THE ENOCH<br>STUDIO</p>
<h2>자작곡 음원 녹음 · 발매를 위한<br>전문 레코딩 스튜디오</h2>
<p class="v-body">내가 쓴 곡을 직접 녹음하고, 음원으로 발매하기 위한 공간입니다.</p>
<p class="v-body">앨범 제작에 대한 모든 과정은 SM엔터테인먼트 · 하이브 · 크래프톤의 건축 시공팀과 새롭게 기획한 전문 레코딩 스튜디오, THE ENOCH STUDIO에서 진행됩니다.</p>
</section><section class="v-sec" id="pro">
{v_label('04', 'PROFESSIONAL CLASS')}
<p class="v-disp">PRO<br>CLASS</p>
<h2>레슨 받던 곳에서,<br>앨범 작업과 보컬 녹음까지</h2>
<p class="v-body">학원 안에 녹음 스튜디오가 있어서, 앨범 작업과 보컬 녹음까지 하는 프로페셔널반을 운영합니다.</p>
<p class="v-body">레슨에서 다듬은 노래와 곡을 같은 학원 안의 THE ENOCH STUDIO에서 녹음하고, 음원으로 만들어 발매까지 이어 갈 수 있어요. 자세한 내용은 방문 상담에서 안내해 드려요.</p>
</section><section class="v-sec" id="faq">
{v_label('05', 'FAQ')}
<h2>녹음 · 음원 제작<br>자주 묻는 질문</h2>
<div class="vfaq">{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)}</div>
</section><section class="v-sec" id="contact">
{v_label('06', 'CONTACT')}
<p class="v-disp">YOUR MUSIC<br>STARTS HERE.</p>
<h2>방문 상담 예약</h2>
<p class="v-body">자세한 문의는 방문 예약을 해 주시면, 더 원활한 상담으로 안내해 드릴게요.</p>
<dl class="v-info">
<dt>ADDRESS</dt><dd>{e(B['name'])}<br>{e(B['address'])}<small>{e(B['directions'])}</small></dd>
<dt>HOURS</dt><dd>평일 13:00–22:00<br>토요일 10:00–18:00<br>일요일 휴무</dd>
<dt>CALL</dt><dd><a href="{TEL}">{e(B['phone'].replace(' ', '-'))}</a></dd>
</dl>
<div class="v-go"><a class="pri" href="{e(C['naverTalk'])}" target="_blank" rel="noopener">네이버 톡톡 <small>방문 예약</small></a><a href="{e(C['kakao'])}" target="_blank" rel="noopener">카카오톡 상담</a><a href="{TEL}">전화 상담</a><a href="{e(C['naverMap'])}" target="_blank" rel="noopener">네이버 지도 <small>길 찾기</small></a></div>
</section>'''
    html_ = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="시흥 녹음실, 시흥 레코딩 스튜디오, 은계 녹음실, 대야역 녹음실, 시흥 음원 제작, 음반 제작, 저작권 등록, 실연자 등록, THE ENOCH STUDIO, 디에녹 스튜디오">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}{M.replace('../', '')}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
{f'<link rel="canonical" href="{url}">' if url else ''}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{SUB_CSS + REV_CSS + V_CSS + VT_CSS}</style>
</head>
<body>
<div class="wrap">
<header><a href="../">← ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<main>
{secs}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>
{HX_JS}
</body>
</html>"""
    os.makedirs(os.path.join(DIST, 'studio'), exist_ok=True)
    open(os.path.join(DIST, 'studio', 'index.html'), 'w', encoding='utf-8').write(html_)
    # 사이트맵 · llms.txt
    if SITE_URL:
        sm = os.path.join(DIST, 'sitemap.xml'); s_ = open(sm, encoding='utf-8').read()
        if url not in s_:
            open(sm, 'w', encoding='utf-8').write(s_.replace('</urlset>', f'<url><loc>{url}</loc></url></urlset>'))
    lp = os.path.join(DIST, 'llms.txt'); l = open(lp, encoding='utf-8').read()
    if '## THE ENOCH STUDIO' not in l:
        sec = f"""## THE ENOCH STUDIO (녹음 스튜디오 · 음원 제작)
- 페이지: [THE ENOCH STUDIO · 시흥 녹음실 · 음원 제작]({U}studio/)
- 에녹실용음악학원의 자작곡 음원 녹음 · 발매용 전문 레코딩 스튜디오. SM엔터테인먼트 · 하이브 · 크래프톤의 건축 시공팀과 새롭게 기획
- THE ENOCH All in One 패키지: 음원 제작을 하고 싶은데 어떻게 시작해야 할지 모르는 분을 위한 패키지. 음반 제작 → 저작권 · 실연자 협회 등록 → 가수 · 작곡가 데뷔의 기회
- 상담: 방문 예약 (네이버 톡톡 · 카카오톡 채널 · 전화 031 315 3666)
{chr(10).join(f'- Q. {q} A. {a}' for q, a in faqs)}

"""
        l = l.replace('## 기본 정보', sec + '## 기본 정보', 1)
        l = l.rstrip('\n') + f"\n- [THE ENOCH STUDIO]({U}studio/): 녹음 스튜디오 · All in One 음원 제작 패키지\n"
        open(lp, 'w', encoding='utf-8').write(l)


build_studio()
print('studio page')

# IndexNow 키 파일 (네이버 · 빙 자동 알림, 2026-12-15 원장님 승인). 알림은 .github/workflows/pages.yml 의 indexnow 단계가 보낸다.
if C.get('indexnowKey'):
    open(os.path.join(DIST, C['indexnowKey'] + '.txt'), 'w', encoding='utf-8').write(C['indexnowKey'])
    print('indexnow key file')
