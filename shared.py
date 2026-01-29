# Shared UI constants and data
COMMON_HEAD = """
<meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<link href="https://fonts.googleapis.com/css2?family=Pretendard:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/icon?family=Material+Icons+Outlined" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
<script src="https://cdn.tailwindcss.com?plugins=forms,typography,container-queries"></script>
<style>body { font-family: 'Pretendard', sans-serif; }</style>
"""

# ========================================
# 공통 네비게이션 헤더 함수
# ========================================
def get_header(current_page):
    """현재 페이지에 따른 네비게이션 헤더 반환"""
    pages = {
        'home': '/',
        'test': '/test',
        'result': '/result',
        'group': '/group-recommendation'
    }
    
    nav_html = f"""
    <!-- 헤더 -->
    <header class="sticky top-0 z-50 border-b border-slate-200 bg-white">
        <div class="flex items-center justify-between w-full px-6 md:px-10 py-4">
            <div class="flex items-center gap-8 max-w-3xl mx-auto w-full px-6">
                <a href="/" class="flex items-center gap-3 text-blue-500 cursor-pointer hover:opacity-80 transition-opacity">
                    <div class="size-8 flex items-center justify-center bg-blue-500 rounded-lg text-white font-bold">G</div>
                    <h2 class="text-slate-900 text-xl font-extrabold">Travis</h2>
                </a>
                <nav class="hidden md:flex items-center gap-8">
                    <a class="text-slate-600 text-sm font-semibold hover:text-blue-500 transition-colors {'text-blue-500 border-b-2 border-blue-500 py-1' if current_page == 'test' else ''}" href="/test">내 MBTI</a>
                    <a class="text-slate-600 text-sm font-semibold hover:text-blue-500 transition-colors {'text-blue-500 border-b-2 border-blue-500 py-1' if current_page == 'result' else ''}" href="/result">AI 여행지 추천</a>
                </nav>
            </div>
        </div>
    </header>
    """
    return nav_html

# ========================================
# 여행지별 관광지 데이터
# ========================================
DESTINATIONS_DATA = {
    "일본": {
        "description": "효율적인 탐험가들(ENTJ + INTP)을 위한 맞춤형 선택",
        "attractions": [
            {
                "name": "Universal Studios Japan",
                "subtitle": "오사카의 엔터테인먼트 성지",
                "icon": "apartment",
                "color": "from-red-400 to-red-600",
                "match": "97%",
                "reason": "다양한 테마 영역을 효율적으로 관광하는 ENTJ와 각 어트랙션의 기술적 메커니즘을 분석하고 싶어하는 INTP를 시간 내에 모두 만족시키는 완벽한 명소입니다.",
                "buttonText": "USJ 둘러보기"
            },
            {
                "name": "21세기 미술관",
                "subtitle": "전통과 현대의 대화",
                "icon": "museum",
                "color": "from-amber-500 to-amber-700",
                "match": "94%",
                "reason": "현대 건축의 우아함을 효율적으로 감상하는 ENTJ와 미술 작품의 철학적 의미와 기술적 표현 방식을 깊이 있게 분석하고 싶은 INTP를 동시에 만족시키는 완벽한 예술 공간입니다.",
                "buttonText": "미술관 둘러보기"
            },
            {
                "name": "도쿄 스카이트리",
                "subtitle": "도시의 최고 관점에서의 경험",
                "icon": "domain",
                "color": "from-blue-400 to-blue-600",
                "match": "91%",
                "reason": "높이 634m에서 도쿄의 모든 것을 한눈에 파악하고 싶은 ENTJ와 건축 구조의 공학적 원리를 탐구하고 싶은 INTP의 욕구를 동시에 충족시킵니다.",
                "buttonText": "스카이트리 둘러보기"
            },
            {
                "name": "교토 철학의 길",
                "subtitle": "전통 문화와 사색의 공간",
                "icon": "temple_buddhist",
                "color": "from-orange-400 to-orange-600",
                "match": "88%",
                "reason": "1.5km의 수로를 따라 산책하며 전통 사원들을 효율적으로 관광하고, 동양 철학에 대해 깊이 있게 사색할 수 있는 명소입니다.",
                "buttonText": "철학의 길 둘러보기"
            }
        ]
    },
    "베트남": {
        "description": "모험심과 문화 탐구를 동시에 즐기는 여행자들을 위한 선택",
        "attractions": [
            {
                "name": "하롱베이 크루즈",
                "subtitle": "자연의 경이로움을 효율적으로 경험",
                "icon": "directions_boat",
                "color": "from-cyan-400 to-cyan-600",
                "match": "96%",
                "reason": "유네스코 세계문화유산인 하롱베이를 짧은 시간에 경험하고, 카스트 지형의 지질학적 특성을 탐구할 수 있습니다.",
                "buttonText": "크루즈 예약"
            },
            {
                "name": "호이안 야간 산책",
                "subtitle": "과거로의 시간 여행",
                "icon": "light_mode",
                "color": "from-yellow-400 to-yellow-600",
                "match": "93%",
                "reason": "15-19세기 무역 도시의 역사를 직접 체험하며, 동남아 전통 건축 문화를 깊이 있게 이해할 수 있습니다.",
                "buttonText": "호이안 투어"
            },
            {
                "name": "사파 트래킹",
                "subtitle": "산악 모험과 소수민족 문화",
                "icon": "hiking",
                "color": "from-green-400 to-green-600",
                "match": "90%",
                "reason": "전략적 트레킹 루트로 효율적으로 산악 경험을 하고, 소수민족 공동체의 생활방식을 직접 관찰하고 분석할 수 있습니다.",
                "buttonText": "사파 트래킹"
            },
            {
                "name": "메콩 델타 투어",
                "subtitle": "물 위의 전통 생활",
                "icon": "agriculture",
                "color": "from-teal-400 to-teal-600",
                "match": "87%",
                "reason": "강줄기를 따라 베트남의 시골 경제와 생태계를 체계적으로 탐사하며, 지속가능한 농업 모델을 학습할 수 있습니다.",
                "buttonText": "메콩 델타 투어"
            }
        ]
    },
    "프랑스": {
        "description": "예술, 문화, 철학을 깊이 있게 탐구하는 지식인들을 위한 선택",
        "attractions": [
            {
                "name": "루브르 박물관",
                "subtitle": "세계 최고의 미술관",
                "icon": "frame_inspect",
                "color": "from-purple-400 to-purple-600",
                "match": "95%",
                "reason": "9,000개 이상의 작품을 체계적으로 관광하고, 서양 미술사의 흐름을 깊이 있게 분석할 수 있는 최고의 장소입니다.",
                "buttonText": "루브르 방문"
            },
            {
                "name": "몽마르트르 언덕",
                "subtitle": "예술가들의 거리",
                "icon": "palette",
                "color": "from-pink-400 to-pink-600",
                "match": "92%",
                "reason": "19세기 예술 혁명의 중심지를 탐방하며, 인상주의 화가들의 창작 배경을 깊이 있게 이해할 수 있습니다.",
                "buttonText": "몽마르트르 투어"
            },
            {
                "name": "베르사유 궁전",
                "subtitle": "왕권과 건축의 정점",
                "icon": "castle",
                "color": "from-amber-400 to-amber-600",
                "match": "91%",
                "reason": "17세기 절대주의 권력의 물리적 구현을 관찰하고, 건축학적 완벽성과 정치 체제의 관계를 분석할 수 있습니다.",
                "buttonText": "베르사유 방문"
            },
            {
                "name": "라틴쿼터 철학 산책",
                "subtitle": "지식의 중심",
                "icon": "school",
                "color": "from-blue-400 to-blue-600",
                "match": "89%",
                "reason": "소르본 대학과 팡테옹을 중심으로 프랑스 철학 전통의 발상지를 탐방하며, 계몽사상의 흔적을 따라갈 수 있습니다.",
                "buttonText": "라틴쿼터 탐방"
            }
        ]
    },
    "이탈리아": {
        "description": "역사와 예술, 그리고 인간의 위대함을 추구하는 이들을 위한 선택",
        "attractions": [
            {
                "name": "피렌체 우피치 미술관",
                "subtitle": "르네상스의 심장",
                "icon": "art_gallery",
                "color": "from-red-400 to-red-600",
                "match": "96%",
                "reason": "르네상스 회화의 걸작들을 시간별로 효율적으로 감상하며, 인간 중심의 미학 철학이 어떻게 진화했는지 추적할 수 있습니다.",
                "buttonText": "우피치 방문"
            },
            {
                "name": "로마 콜로세움",
                "subtitle": "고대 제국의 웅장함",
                "icon": "important_devices",
                "color": "from-orange-400 to-orange-600",
                "match": "93%",
                "reason": "2,000년 된 고대 건축의 공학적 기적을 직접 경험하고, 로마 제국의 정치 구조와 사회 체제를 분석할 수 있습니다.",
                "buttonText": "콜로세움 방문"
            },
            {
                "name": "베네치아 대운하",
                "subtitle": "물 위의 예술 도시",
                "icon": "directions_boat",
                "color": "from-cyan-400 to-cyan-600",
                "match": "90%",
                "reason": "중세 무역 도시의 건축 기술과 예술적 감각을 고드올라 여행 중에 직접 관찰하며, 해상 공화국의 역사를 이해할 수 있습니다.",
                "buttonText": "베네치아 투어"
            },
            {
                "name": "바티칸 박물관",
                "subtitle": "인류의 영적 유산",
                "icon": "temple_buddhist",
                "color": "from-yellow-400 to-yellow-600",
                "match": "88%",
                "reason": "미켈란젤로의 시스티나 예배당과 라파엘로의 작품을 통해 종교 미술의 정점을 경험하고, 르네상스 정신을 체득할 수 있습니다.",
                "buttonText": "바티칸 방문"
            }
        ]
    }
}

# ========================================
# 페이지 1: 메인 랜딩 페이지
# ========================================
