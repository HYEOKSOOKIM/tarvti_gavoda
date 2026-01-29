from flask import Blueprint, render_template_string
import json
from shared import DESTINATIONS_DATA, get_header

bp = Blueprint("group", __name__)

@bp.route('/group-recommendation')
def group_recommendation():
    # AI 그룹 추천 결과 페이지
    destinations_json = json.dumps(DESTINATIONS_DATA, ensure_ascii=False)
    
    html_template = f"""<!DOCTYPE html><html class="light" lang="ko"><head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>TraVis | Travis AI 그룹 여행 추천 결과</title>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Pretendard:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
    <style>
        body {{ font-family: 'Pretendard', sans-serif; }}
        .hide-scrollbar::-webkit-scrollbar {{ display: none; }}
        .hide-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
    </style>
    </head>
    <body class="bg-slate-50">
    <div class="relative flex min-h-screen w-full flex-col overflow-x-hidden">
        {get_header('group')}
        
        <!-- 메인 콘텐츠 -->
        <main class="flex-1 max-w-3xl mx-auto w-full px-6 pb-20">
            <!-- 타이틀 -->
            <div class="py-10 text-center">
                <h1 class="text-slate-900 tracking-tight text-4xl font-extrabold leading-tight pb-8">우리 그룹 분석</h1>
            </div>
            
            <!-- 그룹 분석 카드 -->
            <div class="bg-white rounded-3xl shadow-lg border border-slate-100 p-8 mb-12">
                <div class="flex flex-col items-center text-center gap-6">
                    <!-- 프로필 이미지 -->
                    <div class="flex -space-x-4">
                        <div class="bg-center bg-no-repeat aspect-square bg-cover rounded-full size-24 ring-4 ring-white shadow-lg" style='background-image: url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22%23137fec%22%3E%3Cpath d=%22M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm3.5-9c.83 0 1.5-.67 1.5-1.5S16.33 8 15.5 8 14 8.67 14 9.5s.67 1.5 1.5 1.5zm-7 0c.83 0 1.5-.67 1.5-1.5S9.33 8 8.5 8 7 8.67 7 9.5 7.67 11 8.5 11zm3.5 6.5c2.33 0 4.31-1.46 5.11-3.5H6.89c.8 2.04 2.78 3.5 5.11 3.5z%22/%3E%3C/svg%3E");'></div>
                        <div class="bg-center bg-no-repeat aspect-square bg-cover rounded-full size-24 ring-4 ring-white shadow-lg" style='background-image: url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22%23137fec%22%3E%3Cpath d=%22M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm3.5-9c.83 0 1.5-.67 1.5-1.5S16.33 8 15.5 8 14 8.67 14 9.5s.67 1.5 1.5 1.5zm-7 0c.83 0 1.5-.67 1.5-1.5S9.33 8 8.5 8 7 8.67 7 9.5 7.67 11 8.5 11zm3.5 6.5c2.33 0 4.31-1.46 5.11-3.5H6.89c.8 2.04 2.78 3.5 5.11 3.5z%22/%3E%3C/svg%3E");'></div>
                    </div>
                    
                    <!-- 그룹 분석 제목 -->
                    <div class="max-w-2xl">
                        <div class="inline-flex items-center px-3 py-1 rounded-full bg-blue-100 text-blue-600 text-xs font-bold uppercase tracking-wider mb-2">여행 궁합 발견</div>
                        <p class="text-slate-900 text-3xl font-extrabold leading-tight tracking-tight">ENTJ + INTP: 효율적인 탐험가들</p>
                        <p class="text-slate-600 text-lg mt-3">자유로운 호기심과 전략적인 계획이 완벽하게 어우러진 조합입니다. 깊이 있는 탐색과 명확한 방향성 사이에서 균형 잡힌 여행을 즐깁니다.</p>
                        
                        <!-- 궁합 지표 -->
                        <div class="mt-8 flex flex-wrap justify-center gap-6">
                            <div class="flex flex-col items-center">
                                <span class="text-blue-500 text-2xl font-black">98%</span>
                                <span class="text-slate-600 text-sm font-medium">시너지 점수</span>
                            </div>
                            <div class="w-px h-10 bg-slate-200"></div>
                            <div class="flex flex-col items-center">
                                <span class="text-blue-500 text-2xl font-black">Active</span>
                                <span class="text-slate-600 text-sm font-medium">여행 템포</span>
                            </div>
                            <div class="w-px h-10 bg-slate-200"></div>
                            <div class="flex flex-col items-center">
                                <span class="text-blue-500 text-2xl font-black">혼합형</span>
                                <span class="text-slate-600 text-sm font-medium">소셜 에너지</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- 여행지 선택 섹션 -->
            <div class="mb-12">
                <div class="flex items-center justify-between px-2 mb-4">
                    <h2 class="text-slate-900 text-2xl font-bold">1. 여행지 선택하기</h2>
                </div>
                <div class="flex gap-4 overflow-x-auto hide-scrollbar pb-4">
                    <button onclick="selectDestination('일본')" class="destination-btn flex h-12 shrink-0 items-center justify-center gap-x-3 rounded-xl bg-blue-500 px-6 shadow-md text-white font-bold hover:bg-blue-600 transition-colors" data-destination="일본">
                        <span class="material-symbols-outlined">flag</span>
                        <p>일본</p>
                    </button>
                    <button onclick="selectDestination('베트남')" class="destination-btn flex h-12 shrink-0 items-center justify-center gap-x-3 rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-destination="베트남">
                        <span class="material-symbols-outlined">flag</span>
                        <p>베트남</p>
                    </button>
                    <button onclick="selectDestination('프랑스')" class="destination-btn flex h-12 shrink-0 items-center justify-center gap-x-3 rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-destination="프랑스">
                        <span class="material-symbols-outlined">flag</span>
                        <p>프랑스</p>
                    </button>
                    <button onclick="selectDestination('이탈리아')" class="destination-btn flex h-12 shrink-0 items-center justify-center gap-x-3 rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-destination="이탈리아">
                        <span class="material-symbols-outlined">flag</span>
                        <p>이탈리아</p>
                    </button>
                </div>
            </div>
            
            <!-- 일정 선택 섹션 -->
            <div class="mb-12">
                <div class="flex items-center justify-between px-2 mb-4">
                    <h2 class="text-slate-900 text-2xl font-bold">2. 일정 선택하기</h2>
                </div>
                <div class="flex gap-4 items-center flex-wrap">
                    <button onclick="selectItinerary('1박2일')" class="itinerary-btn flex h-12 shrink-0 items-center justify-center rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-itinerary="1박2일">
                        <span>1박 2일</span>
                    </button>
                    <button onclick="selectItinerary('2박3일')" class="itinerary-btn flex h-12 shrink-0 items-center justify-center rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-itinerary="2박3일">
                        <span>2박 3일</span>
                    </button>
                    <button onclick="selectItinerary('3박4일')" class="itinerary-btn flex h-12 shrink-0 items-center justify-center rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-itinerary="3박4일">
                        <span>3박 4일</span>
                    </button>
                    <button onclick="selectItinerary('4박5일')" class="itinerary-btn flex h-12 shrink-0 items-center justify-center rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-itinerary="4박5일">
                        <span>4박 5일</span>
                    </button>
                    <button onclick="selectItinerary('5박6일')" class="itinerary-btn flex h-12 shrink-0 items-center justify-center rounded-xl bg-white border border-slate-200 px-6 text-slate-700 font-medium hover:border-blue-500 transition-all" data-itinerary="5박6일">
                        <span>5박 6일</span>
                    </button>
                </div>
            </div>
            
            <!-- 맞춤형 AI 일정 생성 버튼 -->
            <div class="text-center mb-16">
                <button onclick="generateCustomItinerary()" class="inline-flex items-center gap-2 px-8 py-3 bg-blue-500 text-white font-bold rounded-xl hover:bg-blue-600 transition-colors shadow-md">
                    <span class="material-symbols-outlined">auto_awesome</span>
                    맞춤형 AI 일정 생성
                </button>
            </div>
            
            <!-- AI 추천 관광지 섹션 -->
            <div id="attractions-section" class="mb-10" style="display: none;"></div>
            
            <!-- 추가 생성 버튼 -->
            <div class="text-center mb-16">
                <button onclick="addMoreAttractions()" class="inline-flex items-center gap-2 px-8 py-3 bg-white border-2 border-blue-500 text-blue-500 font-bold rounded-xl hover:bg-blue-50 transition-colors">
                    <span class="material-symbols-outlined">add</span>
                    추가 생성
                </button>
            </div>
            
            <!-- 그룹 궁합 섹션 -->
            <div class="bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white rounded-3xl shadow-2xl p-8 md:p-16 overflow-hidden relative">
                <a href="/result" class="absolute top-6 left-6 inline-flex items-center justify-center w-12 h-12 rounded-full bg-white/10 hover:bg-white/20 transition-colors z-20">
                    <span class="material-symbols-outlined text-white">arrow_back</span>
                </a>
                <div class="relative z-10 flex flex-col md:flex-row items-center gap-10">
                    <div class="flex-1">
                        <h2 class="text-3xl font-bold mb-4">우리 그룹이 잘 맞는 이유</h2>
                        <div class="space-y-4">
                            <div class="flex gap-4">
                                <div class="size-10 rounded-full bg-white/10 flex items-center justify-center shrink-0">
                                    <span class="material-symbols-outlined text-blue-400">analytics</span>
                                </div>
                                <p class="text-slate-300"><strong class="text-white">기획 스타일:</strong> ENTJ가 전체적인 루트를 설계하면, INTP가 여행을 특별하게 만들어줄 숨은 명소들을 찾아냅니다.</p>
                            </div>
                            <div class="flex gap-4">
                                <div class="size-10 rounded-full bg-white/10 flex items-center justify-center shrink-0">
                                    <span class="material-symbols-outlined text-blue-400">speed</span>
                                </div>
                                <p class="text-slate-300"><strong class="text-white">템포:</strong> 고효율 여행과 지적 호기심이 만났습니다. 디테일을 놓치지 않으면서도 많은 곳을 경험할 수 있습니다.</p>
                            </div>
                            <div class="flex gap-4">
                                <div class="size-10 rounded-full bg-white/10 flex items-center justify-center shrink-0">
                                    <span class="material-symbols-outlined text-blue-400">people</span>
                                </div>
                                <p class="text-slate-300"><strong class="text-white">관계성:</strong> 서로 다른 관점에서 여행을 바라보며, 깊은 대화 속에서 둘만의 추억을 만들어갑니다.</p>
                            </div>
                        </div>
                    </div>
                    <!-- 궁합 차트 -->
                    <div class="flex-1 w-full max-w-xs bg-white/5 rounded-2xl p-6 border border-white/10">
                        <h4 class="font-bold text-center mb-6">그룹 궁합 차트</h4>
                        <div class="space-y-6">
                            <div>
                                <div class="flex justify-between text-xs font-bold mb-1 uppercase tracking-widest text-slate-400">
                                    <span>논리 일치도</span>
                                    <span>100%</span>
                                </div>
                                <div class="h-2 w-full bg-white/10 rounded-full overflow-hidden">
                                    <div class="h-full bg-blue-500 rounded-full w-[100%]"></div>
                                </div>
                            </div>
                            <div>
                                <div class="flex justify-between text-xs font-bold mb-1 uppercase tracking-widest text-slate-400">
                                    <span>에너지 싱크</span>
                                    <span>85%</span>
                                </div>
                                <div class="h-2 w-full bg-white/10 rounded-full overflow-hidden">
                                    <div class="h-full bg-blue-500 rounded-full w-[85%]"></div>
                                </div>
                            </div>
                            <div>
                                <div class="flex justify-between text-xs font-bold mb-1 uppercase tracking-widest text-slate-400">
                                    <span>모험 성향</span>
                                    <span>92%</span>
                                </div>
                                <div class="h-2 w-full bg-white/10 rounded-full overflow-hidden">
                                    <div class="h-full bg-blue-500 rounded-full w-[92%]"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="absolute -bottom-20 -right-20 size-64 bg-blue-500/20 blur-[100px] rounded-full"></div>
                <div class="absolute -top-20 -left-20 size-64 bg-blue-500/10 blur-[100px] rounded-full"></div>
            </div>
        </main>
    </div>
    
    <script>
        const destinationsData = {destinations_json};
        let currentDestination = '일본';
        let selectedItinerary = null;
        let visibleCount = 2;
        
        function selectDestination(destination) {{
            currentDestination = destination;
            visibleCount = 2;
            
            // 버튼 스타일 업데이트
            document.querySelectorAll('.destination-btn').forEach(btn => {{
                if (btn.dataset.destination === destination) {{
                    btn.classList.remove('bg-white', 'border', 'border-slate-200', 'text-slate-700');
                    btn.classList.add('bg-blue-500', 'shadow-md', 'text-white');
                }} else {{
                    btn.classList.remove('bg-blue-500', 'shadow-md', 'text-white');
                    btn.classList.add('bg-white', 'border', 'border-slate-200', 'text-slate-700');
                }}
            }});
            
            renderAttractions();
        }}
        
        function selectItinerary(itinerary) {{
            selectedItinerary = itinerary;
            
            // 버튼 스타일 업데이트
            document.querySelectorAll('.itinerary-btn').forEach(btn => {{
                if (btn.dataset.itinerary === itinerary) {{
                    btn.classList.remove('bg-white', 'border', 'border-slate-200', 'text-slate-700');
                    btn.classList.add('bg-blue-500', 'shadow-md', 'text-white');
                }} else {{
                    btn.classList.remove('bg-blue-500', 'shadow-md', 'text-white');
                    btn.classList.add('bg-white', 'border', 'border-slate-200', 'text-slate-700');
                }}
            }});
        }}

        function generateCustomItinerary() {{
            if (!selectedItinerary) {{
                alert('일정을 선택해주세요');
                return;
            }}
            
            // 섹션 표시
            const section = document.getElementById('attractions-section');
            section.style.display = 'block';
            
            // 렌더링
            renderAttractions();
            
            // 부드럽게 스크롤
            section.scrollIntoView({{ behavior: 'smooth' }});
        }}
        
        function renderAttractions() {{
            const section = document.getElementById('attractions-section');
            const data = destinationsData[currentDestination];
            const attractions = data.attractions.slice(0, visibleCount);
            
            let html = `
                <div class="flex flex-col gap-2 px-2 mb-8">
                    <h2 class="text-slate-900 text-2xl font-bold tracking-tight">${{currentDestination}}의 AI 추천 관광지</h2>
                    <p class="text-slate-600">${{data.description}}</p>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            `;
            
            attractions.forEach((attr, idx) => {{
                html += `
                    <div class="group bg-white rounded-2xl overflow-hidden shadow-sm hover:shadow-xl transition-all border border-slate-100">
                        <div class="relative h-64 overflow-hidden">
                            <div class="absolute inset-0 bg-gradient-to-br ${{attr.color}} flex items-center justify-center">
                                <span class="material-symbols-outlined text-white" style="font-size: 120px;">${{attr.icon}}</span>
                            </div>
                            <div class="absolute top-4 left-4 bg-blue-500 text-white px-3 py-1 rounded-lg shadow-lg flex items-center gap-1 text-xs font-bold">
                                <span class="material-symbols-outlined text-xs">auto_awesome</span> ${{attr.match}} 일치
                            </div>
                        </div>
                        <div class="p-6">
                            <div class="flex justify-between items-start mb-4">
                                <div>
                                    <h3 class="text-2xl font-bold text-slate-900">${{attr.name}}</h3>
                                    <p class="text-slate-500 font-medium">${{attr.subtitle}}</p>
                                </div>
                                <button class="p-2 rounded-full bg-slate-100 text-slate-600 hover:bg-blue-100 hover:text-blue-500 transition-colors">
                                    <span class="material-symbols-outlined">favorite</span>
                                </button>
                            </div>
                            <div class="bg-blue-50 rounded-xl p-4 border border-blue-100 mb-4">
                                <p class="text-blue-600 text-sm font-bold flex items-center gap-1 mb-2">
                                    <span class="material-symbols-outlined text-sm">psychology</span> AI 추천 이유
                                </p>
                                <p class="text-slate-700 text-sm leading-relaxed italic">
                                    "${{attr.reason}}"
                                </p>
                            </div>
                            <button class="w-full py-3 px-4 bg-white text-slate-900 font-bold rounded-xl border border-slate-200 hover:bg-blue-500 hover:text-white transition-colors">${{attr.buttonText}}</button>
                        </div>
                    </div>
                `;
            }});
            
            html += '</div>';
            section.innerHTML = html;
        }}
        
        function addMoreAttractions() {{
            const data = destinationsData[currentDestination];
            if (visibleCount < data.attractions.length) {{
                visibleCount = data.attractions.length;
            }} else {{
                visibleCount += 2;
            }}
            renderAttractions();
        }}
        
        // 초기 렌더링
        renderAttractions();
    </script>
    </body></html>
    """
    return render_template_string(html_template)

# ========================================
# 앱 실행
# ========================================
