from flask import Blueprint, render_template_string, session
from shared import COMMON_HEAD, get_header
from db_utils import get_db

bp = Blueprint("result", __name__)

@bp.route('/result')
def result():
    # DB에서 가장 최근 제출 데이터 조회
    survey_id = session.get('survey_id')
    travti_label = "UNKNOWN"
    result_description = "당신의 여행 스타일을 분석 중입니다."
    
    if survey_id:
        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute("SELECT TraVTI_Label FROM survey_responses WHERE ID = ?", (survey_id,))
            row = cursor.fetchone()
            if row and row[0]:
                travti_label = row[0]
                # TraVTI_Label에 따른 설명 매핑
                descriptions = {
                    "INTP": "논리적 탐험가",
                    "ESTJ": "효율적 리더",
                    "ENFP": "자유로운 모험가",
                    "INFJ": "신비한 영혼의 여행객",
                    "ENTP": "도전적 발견자",
                    "ISFP": "감성적 여유로운 여행객",
                    "ISTJ": "계획적 방문객",
                    "ESFP": "사교적 축제 열정가"
                }
                result_description = descriptions.get(travti_label, "세련된 도시의 미식가\n'The Urban Foodie'")
        except Exception as e:
            print(f"DB 조회 오류: {e}")
    
    # 모든 MBTI 타입
    all_mbti_types = ["INTP", "ESTJ", "ENFP", "INFJ", "ENTP", "ISFP", "ISTJ", "ESFP"]
    # MBTI 타입 버튼들을 HTML로 생성
    mbti_buttons = "".join([f'<button onclick="addMbti(\'{m}\')" class="py-2 bg-slate-50 hover:bg-blue-50 rounded-lg font-bold border border-slate-200">{m}</button>' for m in all_mbti_types])
    html_template = f"""<!DOCTYPE html><html><head>{COMMON_HEAD}<title>Your Result</title></head>
    <body class="bg-slate-50 min-h-screen">
        {get_header('result')}
        <!-- 메인 콘텐츠 -->
        <main class="max-w-2xl mx-auto px-6 py-16">
            <!-- 결과 섹션 -->
            <section class="text-center mb-16">
                <!-- 결과 아이콘 -->
                <div class="inline-block p-4 bg-blue-50 rounded-full mb-6 text-blue-500"><span class="material-symbols-outlined text-6xl">restaurant</span></div>
                <!-- 결과 제목 -->
                <h2 class="text-lg font-semibold text-blue-500 mb-2">당신의 여행 스타일은</h2>
                <h1 class="text-5xl font-bold mb-6">{travti_label}</h1>
                <p class="text-xl text-blue-500 font-semibold mb-6">{result_description}</p>
                <!-- 결과 설명 -->
                <p class="text-lg text-slate-500 mb-16">현지인만 아는 미슐랭 가이드 맛집에서의 한 끼가 당신에겐 더 중요하죠.</p>
                
                <!-- 동행자 MBTI 선택 섹션 -->
                <div class="text-left border-b border-slate-200 pb-4 mb-8">
                    <h3 class="text-2xl font-bold mb-1">동행자 추가하기</h3>
                </div>
                <!-- MBTI 그리드 (내 MBTI + 추가된 MBTI들 + 추가 버튼) -->
                <div class="grid grid-cols-2 gap-6" id="mbti-grid">
                    <!-- 내 MBTI 표시 -->
                    <div class="bg-white p-6 rounded-2xl shadow-md border border-slate-100 flex items-center gap-5">
                        <div class="w-16 h-16 rounded-full bg-blue-50 flex items-center justify-center text-blue-500"><span class="material-symbols-outlined text-3xl">account_circle</span></div>
                        <div class="text-left"><span class="text-[10px] bg-slate-900 text-white px-1.5 py-0.5 rounded">Me</span><h4 class="font-black text-2xl text-blue-500">{travti_label}</h4></div>
                    </div>
                    <!-- 동행자 추가 드롭 존 -->
                    <div ondragover="allowDrop(event)" ondrop="handleDrop(event)" class="border-2 border-dashed border-blue-300 bg-blue-50 p-8 rounded-2xl flex flex-col items-center justify-center gap-3 text-blue-400 transition-all hover:border-blue-500 hover:bg-blue-100" id="add-button">
                        <span class="material-symbols-outlined text-5xl">person_add</span>
                        <div class="text-center">
                            <p class="text-sm font-semibold text-blue-600">우측 친구를 드래그하여</p>
                            <p class="text-sm font-semibold text-blue-600">동행자를 추가하세요</p>
                        </div>
                    </div>
                </div>
            </section>

            <!-- MBTI 선택 박스 (숨겨짐 상태로 시작) -->
            <div id="selector-box" class="hidden bg-white p-8 rounded-3xl shadow-xl border border-blue-100 mt-10">
                <h4 class="font-bold mb-6 text-lg text-left">추가할 MBTI 선택</h4>
                <div class="grid grid-cols-4 gap-4" id="mbti-buttons-container">
                    <!-- MBTI 버튼들 (동적 생성) -->
                    {{{{ mbti_buttons|safe }}}}
                </div>
            </div>

            <!-- AI 추천 섹션 -->
            <section class="mt-20 text-center"><div class="bg-blue-50 rounded-3xl p-12">
                <h3 class="text-2xl font-bold mb-4">Travis AI의 맞춤 여행지 추천</h3>
                <a href="/group-recommendation" class="bg-blue-500 text-white font-bold py-4 px-10 rounded-full inline-block cursor-pointer hover:bg-blue-600 transition-colors">여행지 추천받기</a>
            </div></section>
        </main>
        <!-- 우측 떠있는 동행자 선택 패널 -->
        <div id="floating-panel-container" style="position: absolute; right: 160px; z-index: 50;">
            <div style="background: white; border-radius: 20px; box-shadow: 0 20px 60px rgba(0,0,0,0.12); padding: 20px; min-width: 180px; border: 1px solid #e5e7eb; backdrop-filter: blur(10px); background-color: rgba(255,255,255,0.95);">
                <p style="font-size: 20px; font-weight: 700; color: #6b7280; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 16px; text-align: center;">친구 목록</p>
                <div style="display: flex; flex-direction: column; gap: 10px;">
                    <div id="friend-kevin" draggable="true" ondragstart="handleDragStart(event, 'kevin')" onclick="addCompanionByClick('kevin')" style="padding: 12px 14px; background: #f9fafb; border: 1.5px solid #e5e7eb; border-radius: 12px; text-align: center; font-weight: 600; font-size: 15px; color: #1f2937; cursor: grab; transition: all 0.2s; user-select: none; box-shadow: 0 1px 3px rgba(0,0,0,0.05);" onmouseenter="if(!this.dataset.disabled) this.style.background='#dbeafe'" onmouseleave="if(!this.dataset.disabled) this.style.background='#f9fafb'">kevin</div>
                    <div id="friend-혁수" draggable="true" ondragstart="handleDragStart(event, '혁수')" onclick="addCompanionByClick('혁수')" style="padding: 12px 14px; background: #f9fafb; border: 1.5px solid #e5e7eb; border-radius: 12px; text-align: center; font-weight: 600; font-size: 15px; color: #1f2937; cursor: grab; transition: all 0.2s; user-select: none; box-shadow: 0 1px 3px rgba(0,0,0,0.05);" onmouseenter="if(!this.dataset.disabled) this.style.background='#dbeafe'" onmouseleave="if(!this.dataset.disabled) this.style.background='#f9fafb'">혁수</div>
                    <div id="friend-재혁" draggable="true" ondragstart="handleDragStart(event, '재혁')" onclick="addCompanionByClick('재혁')" style="padding: 12px 14px; background: #f9fafb; border: 1.5px solid #e5e7eb; border-radius: 12px; text-align: center; font-weight: 600; font-size: 15px; color: #1f2937; cursor: grab; transition: all 0.2s; user-select: none; box-shadow: 0 1px 3px rgba(0,0,0,0.05);" onmouseenter="if(!this.dataset.disabled) this.style.background='#dbeafe'" onmouseleave="if(!this.dataset.disabled) this.style.background='#f9fafb'">재혁</div>
                    <div id="friend-민웅" draggable="true" ondragstart="handleDragStart(event, '민웅')" onclick="addCompanionByClick('민웅')" style="padding: 12px 14px; background: #f9fafb; border: 1.5px solid #e5e7eb; border-radius: 12px; text-align: center; font-weight: 600; font-size: 15px; color: #1f2937; cursor: grab; transition: all 0.2s; user-select: none; box-shadow: 0 1px 3px rgba(0,0,0,0.05);" onmouseenter="if(!this.dataset.disabled) this.style.background='#dbeafe'" onmouseleave="if(!this.dataset.disabled) this.style.background='#f9fafb'">민웅</div>
                </div>
            </div>
        </div>

        <!-- 결과 페이지 스크립트 -->
        <script>
            // 추가된 MBTI 목록 (초기값: 예측된 MBTI로 설정)
            const addedMbti = ["{travti_label}"];
            // 모든 MBTI 타입
            const allMbtiTypes = {json.dumps(all_mbti_types)};

            // 페이지 로드 시 버튼 업데이트 및 스크롤 핸들러 설정
            window.addEventListener('load', function() {{
                updateMbtiButtons();
                updateFloatingPanelPosition();
            }});

            // 스크롤 이벤트에서 플로팅 패널 위치 업데이트
            window.addEventListener('scroll', function() {{
                updateFloatingPanelPosition();
            }});

            function updateFloatingPanelPosition() {{
                const panel = document.getElementById('floating-panel-container');
                if (panel) {{
                    const scrollY = window.scrollY;
                    const viewportHeight = window.innerHeight;
                    const targetY = scrollY + (viewportHeight / 2) - 150;
                    panel.style.top = targetY + 'px';
                }}
            }}

            // MBTI 선택 박스 토글 (보이기/숨기기)
            function toggleSelector() {{
                const box = document.getElementById('selector-box');
                box.classList.toggle('hidden');
                box.scrollIntoView({{ behavior: 'smooth' }});
            }}

            // Drag & Drop handlers for floating companions
            function handleDragStart(e, name) {{
                e.dataTransfer.setData('text/plain', name);
            }}

            function allowDrop(e) {{
                e.preventDefault();
            }}

            function handleDrop(e) {{
                e.preventDefault();
                const name = e.dataTransfer.getData('text/plain');
                if (!name) return;
                // add companion card
                addCompanionCard(name);
            }}

            function addCompanionCard(name) {{
                if (addedMbti.includes(name)) return;
                addedMbti.push(name);
                updateFloatingFriendState(name);

                const grid = document.getElementById('mbti-grid');
                const newCard = document.createElement('div');
                newCard.className = 'bg-white p-6 rounded-2xl shadow-md border border-slate-100 flex items-center gap-5 relative';
                newCard.innerHTML = `
                    <div class="w-16 h-16 rounded-full bg-blue-50 flex items-center justify-center text-blue-500">
                        <span class="material-symbols-outlined text-3xl">account_circle</span>
                    </div>
                    <div class="text-left">
                        <h4 class="font-black text-2xl text-blue-500">${{name}}</h4>
                        <div class="text-sm text-slate-400">동행자</div>
                    </div>
                    <button onclick="deleteMbti('${{name}}', this.closest('div'))" class="absolute top-2 right-2 text-gray-400 hover:text-red-500 transition-colors">
                        <span class="material-symbols-outlined text-xl">close</span>
                    </button>
                `;

                // insert before add-button element
                const addButton = document.getElementById('add-button');
                grid.insertBefore(newCard, addButton);
            }}

            function addCompanionByClick(name) {{
                addCompanionCard(name);
            }}

            function updateFloatingFriendState(name) {{
                const friendEl = document.getElementById('friend-' + name);
                if (friendEl) {{
                    friendEl.dataset.disabled = 'true';
                    friendEl.style.background = '#d1d5db';
                    friendEl.style.color = '#9ca3af';
                    friendEl.style.cursor = 'not-allowed';
                    friendEl.style.opacity = '0.6';
                    friendEl.draggable = false;
                    friendEl.onclick = null;
                }}
            }}

            function enableFloatingFriendState(name) {{
                const friendEl = document.getElementById('friend-' + name);
                if (friendEl) {{
                    friendEl.dataset.disabled = '';
                    friendEl.style.background = '#f9fafb';
                    friendEl.style.color = '#1f2937';
                    friendEl.style.cursor = 'grab';
                    friendEl.style.opacity = '1';
                    friendEl.draggable = true;
                    friendEl.onclick = function() {{ addCompanionByClick(name); }};
                }}
            }}

            // MBTI 버튼 업데이트 (이미 추가된 MBTI는 비활성화)
            function updateMbtiButtons() {{
                const container = document.getElementById('mbti-buttons-container');
                container.innerHTML = '';
                
                allMbtiTypes.forEach(mbti => {{
                    const button = document.createElement('button');
                    button.textContent = mbti;
                    button.className = 'py-2 rounded-lg font-bold border border-slate-200';
                    
                    // 이미 추가된 MBTI는 비활성화
                    if (addedMbti.includes(mbti)) {{
                        button.className += ' bg-gray-200 text-gray-400 cursor-not-allowed';
                        button.disabled = true;
                    }} else {{
                        button.className += ' bg-slate-50 hover:bg-blue-50';
                        button.onclick = function() {{ addMbti(mbti); }};
                    }}
                    
                    container.appendChild(button);
                }});
            }}

            // MBTI 추가 함수
            function addMbti(type) {{
                // 이미 추가된 것이면 중단
                if (addedMbti.includes(type)) {{
                    return;
                }}

                // 추가된 목록에 추가
                addedMbti.push(type);

                // 새로운 MBTI 카드 생성
                const grid = document.getElementById('mbti-grid');
                const newCard = document.createElement('div');
                newCard.className = 'bg-white p-6 rounded-2xl shadow-md border border-slate-100 flex items-center gap-5 relative';
                newCard.innerHTML = `
                    <div class="w-16 h-16 rounded-full bg-blue-50 flex items-center justify-center text-blue-500">
                        <span class="material-symbols-outlined text-3xl">account_circle</span>
                    </div>
                    <div class="text-left">
                        <h4 class="font-black text-2xl text-blue-500">${{type}}</h4>
                    </div>
                    <button onclick="deleteMbti('${{type}}', this.closest('div'))" class="absolute top-2 right-2 text-gray-400 hover:text-red-500 transition-colors">
                        <span class="material-symbols-outlined text-xl">close</span>
                    </button>
                `;
                
                // 추가 버튼 앞에 새로운 카드 삽입
                const addButton = document.getElementById('add-button');
                grid.insertBefore(newCard, addButton);

                // 버튼 업데이트
                updateMbtiButtons();

                // 선택 박스 닫기
                document.getElementById('selector-box').classList.add('hidden');
            }}

            // MBTI 삭제 함수
            function deleteMbti(type, cardElement) {{
                // 추가된 목록에서 제거
                const index = addedMbti.indexOf(type);
                if (index > -1) {{
                    addedMbti.splice(index, 1);
                }}

                // 카드 제거
                cardElement.remove();

                // 플로팅 아이콘 다시 활성화
                enableFloatingFriendState(type);

                // 버튼 업데이트
                updateMbtiButtons();
            }}
        </script>
    </body></html>
    """
    return render_template_string(html_template, mbti_buttons=mbti_buttons, all_mbti_types=all_mbti_types)

# ========================================
# 페이지 4: AI 그룹 추천 결과 페이지
# ========================================
