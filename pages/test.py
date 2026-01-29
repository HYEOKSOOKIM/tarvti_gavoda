from flask import Blueprint, render_template_string, request, session
import json
import time
import joblib
import pandas as pd
from shared import COMMON_HEAD, get_header
from db_utils import get_db, generate_next_id

bp = Blueprint("test", __name__)

@bp.route('/test', methods=['GET', 'POST'])
def test():
    # 테스트 질문 데이터 정의
    questions = {
        1: {
            "title": "당신의 지도 앱(구글 맵) 상태는 어떤가요?",
            "subtitle": "여행 준비 스타일을 알려주세요",
            "options": [
                {"text": "가야 할 곳들이 동선별로 핀과 메모로 빽빽하게 저장되어 있다", "icon": "map"},
                {"text": "일단 유명한 곳 몇 개만 대충 찍어둔 상태다", "icon": "location_on"}
            ]
        },
        2: {
            "title": "이제 공항으로 가야죠. 언제쯤 도착하실 예정인가요?",
            "subtitle": "당신의 공항 도착 시간 스타일은?",
            "options": [
                {"text": "어떤 변수가 생길지 모르니 최소 3시간 전에는 도착해야 안심된다", "icon": "flight"},
                {"text": "면세 쇼핑 계획이 없다면 1.5~2시간 전에도 충분하다", "icon": "schedule"}
            ]
        },
        3: {
            "title": "이번 여행의 숙소를 고를 때 가장 중요했던 기준은 무엇이었나요?",
            "subtitle": "당신의 숙소 선택 기준은?",
            "options": [
                {"text": "동선 낭비가 없는 최적의 위치와 편리한 교통편", "icon": "hotel"},
                {"text": "위치가 조금 멀더라도 숙소 자체의 무드와 특별한 감성", "icon": "mood"}
            ]
        },
        4: {
            "title": "식당 예약 전 체크할게요. 이건 절대 못 드시죠?",
            "subtitle": "당신의 음식 기피 사항을 선택해주세요",
            "options": [
                {"text": "고수, 오이, 마라, 해산물 등 기피 음식이 있다", "icon": "restaurant"},
                {"text": "특별히 기피하는 음식이 없다", "icon": "done"}
            ]
        },
        5: {
            "title": "만족스러운 점심 식사 후, 당신의 본능이 이끄는 첫 행동은?",
            "subtitle": "당신의 여행 에너지는?",
            "options": [
                {"text": "에너지가 올라왔어요! 새로운 동네가 궁금하니 바로 탐험을 시작한다", "icon": "explore"},
                {"text": "배도 부르니 일단 숙소로 들어가 침대에 누워 잠시 숨을 돌린다", "icon": "hotel"}
            ]
        },
        6: {
            "title": "본격적인 도심 탐험! 오늘 당신의 보행 스타일은 어떤가요?",
            "subtitle": "당신의 체력 레벨은?",
            "options": [
                {"text": "저질체력 - 걷는 건 최소한으로! 택시가 제 여행의 동반자예요", "icon": "local_taxi"},
                {"text": "보통체력 - 걸을 수는 있지만 적당히 카페가 나오면 쉬어가야 해요", "icon": "directions_walk"},
                {"text": "좋은체력 - 땡볕에 걷는 것만 아니면 하루 종일도 오케이!", "icon": "hiking"},
                {"text": "강철체력 - 내 두 다리만 있다면 어디든 갈 수 있죠!", "icon": "directions_run"}
            ]
        },
        7: {
            "title": "거리를 걷는 지금, 당신의 시선은 주로 어디에 머무나요?",
            "subtitle": "당신의 관찰 스타일은?",
            "options": [
                {"text": "눈앞의 선명한 색감, 거리의 소음, 맛있는 냄새 등 오감을 온전히 즐긴다", "icon": "visibility"},
                {"text": "이 풍경이 주는 영감과 내가 지금 여기서 느끼는 상념에 젖어든다", "icon": "light_mode"}
            ]
        },
        8: {
            "title": "아뿔싸, 골목을 걷다 길을 잃었습니다. 어떡하죠?",
            "subtitle": "당신의 길 잃음 대처법은?",
            "options": [
                {"text": "당황하지 않고 주변 현지인에게 바로 말을 걸어 길을 묻는다", "icon": "people"},
                {"text": "구글 맵을 다시 켜고 스스로 길을 찾아낼 때까지 집중한다", "icon": "map"}
            ]
        },
        9: {
            "title": "가이드가 랜드마크 앞에서 설명을 시작합니다. 어떤 이야기에 더 끌리나요?",
            "subtitle": "당신의 정보 선호도는?",
            "options": [
                {"text": "이 건물의 정확한 제작 연도와 독특한 건축 양식의 디테일한 정보", "icon": "info"},
                {"text": "이 장소에 얽힌 비극적인 전설이나 시대적 배경이 주는 드라마틱한 서사", "icon": "history"}
            ]
        },
        10: {
            "title": "애써 찾아간 맛집! 당신은 이 식당을 왜 선택했었나요?",
            "subtitle": "당신의 선택 기준은?",
            "options": [
                {"text": "리뷰가 검증된 곳이자, 사진이 예쁘게 나와 실패 없는 핫플이라서", "icon": "star"},
                {"text": "왠지 모를 이끌림! 나만 아는 아지트 같은 숨은 노포의 느낌이라서", "icon": "favorite"}
            ]
        },
        11: {
            "title": "그런데 줄이 2시간이나 되네요! 동행자와 논의해야 합니다.",
            "subtitle": "당신의 의사결정 방식은?",
            "options": [
                {"text": "2시간을 여기서 다 쓰는 건 비효율적이야. 다른 대안을 찾아보자", "icon": "task_alt"},
                {"text": "기다리는 것도 여행의 추억 아닐까? 네가 원한다면 끝까지 기다려볼게", "icon": "favorite_border"}
            ]
        },
        12: {
            "title": "친구가 꼭 가고 싶어 했던 카페가 문을 닫았다면? 당신의 첫 마디는?",
            "subtitle": "당신의 대처 방식은?",
            "options": [
                {"text": "근처에 비슷한 분위기의 별점 높은 곳이 또 있어. 그리로 가자", "icon": "lightbulb"},
                {"text": "아이고, 진짜 아쉽겠다... 너 여기 정말 기대 많이 했을 텐데", "icon": "sentiment_satisfied"}
            ]
        },
        13: {
            "title": "함께 온 부모님이 다리가 아프다며 남은 일정을 취소하자고 하십니다.",
            "subtitle": "당신의 반응은?",
            "options": [
                {"text": "상황을 분석해서 이동을 최소화한 다른 효율적인 동선을 바로 짜볼게요", "icon": "construction"},
                {"text": "무리하게 계획을 짠 건 아닌지 죄송하네요. 오늘은 여기서 푹 쉬어요", "icon": "healing"}
            ]
        },
        14: {
            "title": "저녁 8시, 로컬 펍에서 활기찬 음악 소리가 들릴 때 당신의 마음은?",
            "subtitle": "당신의 저녁 선호도는?",
            "options": [
                {"text": "낯선 사람과도 기분 좋게 건배할 수 있는 그 분위기에 합류하고 싶다", "icon": "celebration"},
                {"text": "숙소에서 조용히 맥주 한 캔 하며 나만의 시간으로 하루를 정리하고 싶다", "icon": "nights_stay"}
            ]
        },
        15: {
            "title": "오늘 밤, 당신의 잔에는 무엇이 채워져 있나요?",
            "subtitle": "당신의 음주 성향은?",
            "options": [
                {"text": "필수 - 여행의 밤은 역시 술이지! 매일 밤 로컬 술을 즐기고 싶어요", "icon": "local_bar"},
                {"text": "선택 - 분위기에 따라 한 잔 정도면 충분해요. 필수는 아니에요", "icon": "coffee"},
                {"text": "불호 - 술보다는 맛있는 음료나 디저트를 즐기는 게 더 좋아요", "icon": "local_drink"}
            ]
        },
        16: {
            "title": "만약 동행자와 가고 싶은 곳이 달라 의견 차이가 생겼다면?",
            "subtitle": "당신의 갈등 해결 방식은?",
            "options": [
                {"text": "서로 시간 낭비하지 말고 2시간 각자 보고 다시 만나는 건 어때?", "icon": "schedule"},
                {"text": "서운하지 않게 조금씩 양보해서 최대한 같이 움직일 수 있는 곳을 찾아보자", "icon": "handshake"}
            ]
        },
        17: {
            "title": "여행을 마치기 전, 기념품 샵에서 마지막 선물을 고르는 당신의 기준은?",
            "subtitle": "당신의 선물 선택 기준은?",
            "options": [
                {"text": "한국보다 얼마나 저렴한지, 실생활에서 잘 쓸 수 있는 물건인지 따져본다", "icon": "shopping_bag"},
                {"text": "여기서만 살 수 있어! 라는 특별한 희소성과 장소의 의미에 집중한다", "icon": "card_giftcard"}
            ]
        },
        18: {
            "title": "내일 상세 일정을 최종적으로 확정하는 타이밍은 언제인가요?",
            "subtitle": "당신의 계획 수립 방식은?",
            "options": [
                {"text": "이미 한국에서 출발 전 시간 단위로 꼼꼼하게 다 짜왔다", "icon": "checklist"},
                {"text": "내일 아침의 기분과 창밖의 날씨를 보고 결정하고 싶다", "icon": "cloud"}
            ]
        },
        19: {
            "title": "이번 여행 전반에 걸쳐 당신이 꿈꾸는 속도는 어느 정도인가요?",
            "subtitle": "당신의 여행 페이스는?",
            "options": [
                {"text": "아침부터 밤까지! 온 에너지를 쏟아붓는 '뽕을 뽑는' 꽉 찬 일정", "icon": "bolt"},
                {"text": "하루 한두 군데만 봐도 충분해요. 여백이 있는 여유로운 일정", "icon": "spa"}
            ]
        },
        20: {
            "title": "가장 마음에 들었던 여행지는 어디인가요?",
            "subtitle": "마지막 질문입니다! 당신을 매료시킨 도시와 이유를 알려주세요.",
            "type": "text",
            "placeholder": "예) 교토 - 전통 일본 건축물의 오래된 감성"
        }

    }
    questions_json = json.dumps(questions)
    
    # 테스트 페이지 HTML 템플릿 (모든 질문을 JavaScript로 관리)
    html_template = f"""
    <!DOCTYPE html><html><head>{COMMON_HEAD}<title>Testing MBTI</title></head>
    <body class="bg-slate-50 min-h-screen">
        {get_header('test')}
        <!-- 메인 콘텐츠 -->
        <main class="pt-12 pb-20 px-6">
            <div class="max-w-2xl mx-auto">
                <!-- 진행 상황 표시 영역 -->
                <div class="mb-12">
                    <div class="flex justify-between items-end mb-4">
                        <div><span class="text-blue-500 font-bold text-sm" id="question-num">Question 01</span><h2 class="text-2xl font-bold mt-1" id="question-subtitle">어떤 여행 취향이든, 다 맞춰주니까</h2></div>
                        <!-- 현재 진행도 (X / 20) 표시 -->
                        <div class="text-sm text-slate-400"><span id="progress-num">1</span> / <span id="progress-max">20</span></div>
                    </div>
                    <!-- 진행 바 -->
                    <div class="w-full bg-gray-200 h-1.5 rounded-full overflow-hidden">
                        <div class="bg-blue-500 h-full" id="progress-bar" style="width: 10%;"></div>
                    </div>
                </div>
                <!-- 질문 제목 -->
                <h1 class="text-3xl font-bold text-center mb-12" id="question-title">내가 선호하는 여행 스타일은?</h1>
                <!-- 선택지 버튼들 -->
                <div class="grid grid-cols-2 gap-4" id="options-container">
                </div>
                <!-- 이전 질문으로 이동 버튼 -->
                <div class="mt-16">
                    <button onclick="goPrev()" id="prev-btn" class="text-slate-400 font-semibold flex items-center gap-2 hover:text-slate-600 transition-colors">← 이전으로</button>
                </div>
            </div>
        </main>
        <!-- 테스트 페이지 스크립트 -->
        <script>
            const QUESTIONS = {questions_json};
            let answers = JSON.parse(localStorage.getItem('answers')) || [];
            let answerIndices = JSON.parse(localStorage.getItem('answer_indices')) || [];
            if (!Array.isArray(answerIndices)) {{ answerIndices = []; }}
            let currentQuestion = 1;

            // 페이지 로드 시 첫 번째 질문 표시
            window.addEventListener('load', function() {{
                displayQuestion(currentQuestion);
            }});

            // 질문 표시 함수
            function displayQuestion(qNum) {{
                const question = QUESTIONS[qNum];
                document.getElementById('question-num').textContent = 'Question ' + String(qNum).padStart(2, '0');
                document.getElementById('question-subtitle').textContent = question.subtitle;
                document.getElementById('question-title').textContent = question.title;
                document.getElementById('progress-num').textContent = qNum;
                document.getElementById('progress-max').textContent = '20';
                document.getElementById('progress-bar').style.width = (qNum * 5) + '%';
                
                // 이전 버튼 활성화/비활성화
                const prevBtn = document.getElementById('prev-btn');
                if (qNum === 1) {{
                    prevBtn.style.color = '#cbd5e1';
                    prevBtn.style.pointerEvents = 'none';
                }} else {{
                    prevBtn.style.color = '#94a3b8';
                    prevBtn.style.pointerEvents = 'auto';
                }}
                
                // 선택지 버튼 생성 또는 텍스트 입력창 생성
                const optionsContainer = document.getElementById('options-container');
                optionsContainer.innerHTML = '';
                
                if (question.type === 'text') {{
                    // 주관식 입력 - 컨테이너를 flex로 중앙정렬
                    optionsContainer.className = 'flex justify-center';
                    
                    const inputDiv = document.createElement('div');
                    inputDiv.className = 'flex flex-col gap-4 w-full max-w-md';
                    
                    const input = document.createElement('input');
                    input.type = 'text';
                    input.id = 'text-answer';
                    input.placeholder = question.placeholder;
                    input.className = 'w-full px-4 py-3 border-2 border-slate-200 rounded-lg focus:outline-none focus:border-blue-500';
                    
                    const submitBtn = document.createElement('button');
                    submitBtn.textContent = '답변 제출';
                    submitBtn.className = 'bg-blue-500 text-white font-bold py-3 px-6 rounded-lg hover:bg-blue-600 transition-colors w-full';
                    submitBtn.onclick = () => {{
                        const textAnswer = document.getElementById('text-answer').value.trim();
                        if (textAnswer) {{
                            selectOption(null, textAnswer);
                        }} else {{
                            alert('도시와 이유를 입력해주세요.');
                        }}
                    }};
                    
                    inputDiv.appendChild(input);
                    inputDiv.appendChild(submitBtn);
                    optionsContainer.appendChild(inputDiv);
                }} else {{
                    // 객관식 선택지
                    optionsContainer.className = 'grid grid-cols-2 gap-4';
                    question.options.forEach((option, idx) => {{
                        const button = document.createElement('button');
                        button.onclick = () => selectOption(idx, option.text);
                        button.className = 'bg-white p-8 rounded-3xl border-2 border-transparent hover:border-blue-200 shadow-sm flex flex-col items-center transition-all cursor-pointer';
                        button.innerHTML = `
                            <div class="w-16 h-16 bg-blue-50 rounded-2xl flex items-center justify-center mb-4 text-blue-500"><span class="material-symbols-outlined text-4xl">${{option.icon}}</span></div>
                            <h3 class="text-xl font-bold">${{option.text}}</h3>
                        `;
                        optionsContainer.appendChild(button);
                    }});
                }}
            }}

            // 옵션 선택 함수
            function selectOption(optionIdx, optionText) {{
                // 답변 저장
                answers[currentQuestion - 1] = optionText;
                answerIndices[currentQuestion - 1] = optionIdx;
                localStorage.setItem('answers', JSON.stringify(answers));
                localStorage.setItem('answer_indices', JSON.stringify(answerIndices));
                
                // 모든 질문 완료 시 (20개 질문)
                if (currentQuestion === 20) {{
                    // 답변을 서버로 제출
                    fetch('/submit-answers', {{
                        method: 'POST',
                        headers: {{ 'Content-Type': 'application/json' }},
                        body: JSON.stringify({{ answers: answers, answer_indices: answerIndices }})
                    }})
                    .then(response => response.json())
                    .then(data => {{
                        if (data.redirect) {{
                            localStorage.removeItem('answers');
                            localStorage.removeItem('answer_indices');
                            window.location.href = data.redirect;
                        }}
                    }});
                }} else {{
                    // 다음 질문 표시 (서버 호출 없음)
                    currentQuestion++;
                    displayQuestion(currentQuestion);
                }}
            }}

            // 이전 질문으로 이동
            function goPrev() {{
                if (currentQuestion > 1) {{
                    currentQuestion--;
                    displayQuestion(currentQuestion);
                }}
            }}
        </script>
    </body></html>
    """
    
    return render_template_string(html_template)

# ========================================
# API: 모든 답변 제출
# ========================================
@bp.route('/submit-answers', methods=['POST'])
def submit_answers():
    data = request.get_json() or {}
    answers = data.get('answers', [])
    answer_indices = data.get('answer_indices', [])

    session['answers'] = answers

    if not answers or len(answers) != 20:
        return {'success': False, 'error': f'Invalid answers count: {len(answers)}'}, 400

    q_vals = []
    for q_num in range(1, 21):
        ans_text = answers[q_num - 1]
        idx = None
        if isinstance(answer_indices, list) and len(answer_indices) >= q_num:
            idx = answer_indices[q_num - 1]
        if q_num == 20:
            q_val = ans_text
        elif q_num == 6:
            stamina_map = [0.2, 0.5, 0.75, 1.0]
            q_val = stamina_map[int(idx)] if isinstance(idx, int) and 0 <= idx < len(stamina_map) else 0.2
        elif q_num == 15:
            alcohol_map = [0.9, 0.5, 0.1]
            q_val = alcohol_map[int(idx)] if isinstance(idx, int) and 0 <= idx < len(alcohol_map) else 0.5
        else:
            if isinstance(idx, int):
                q_val = 0 if idx == 0 else 1
            else:
                q_val = 0
        q_vals.append(q_val)

    q_vals_numeric = []
    for i, val in enumerate(q_vals):
        if i == 19:
            q_vals_numeric.append(val)
        else:
            try:
                q_vals_numeric.append(float(val))
            except Exception:
                q_vals_numeric.append(0.0)

    # 스코어 계산: 인덱스 = Q번호 - 1
    # E/I: Q5[4], Q8[7], Q14[13], Q19[18] (weight Q19: 1.5)
    # S/N: Q7[6], Q9[8], Q10[9], Q17[16] (weight Q10: 1.5)
    # T/F: Q11[10], Q12[11], Q13[12], Q16[15] (weight Q13: 1.5)
    # J/P: Q1[0], Q2[1], Q3[2], Q18[17] (weight Q18: 1.5)
    score_ei = (q_vals_numeric[4] + q_vals_numeric[7] + q_vals_numeric[13] + q_vals_numeric[18] * 1.5) / 4.5
    score_sn = (q_vals_numeric[6] + q_vals_numeric[8] + q_vals_numeric[9] * 1.5 + q_vals_numeric[16]) / 4.5
    score_tf = (q_vals_numeric[10] + q_vals_numeric[11] + q_vals_numeric[12] * 1.5 + q_vals_numeric[15]) / 4.5
    score_jp = (q_vals_numeric[0] + q_vals_numeric[1] + q_vals_numeric[2] + q_vals_numeric[17] * 1.5) / 4.5

    stamina = q_vals_numeric[5]
    alcohol = q_vals_numeric[14]

    survey_id = generate_next_id()
    db = get_db()
    cursor = db.cursor()

    # 모델 로드 및 예측
    try:
        # 메타데이터 로드 (컬럼 정보 확인)
        with open('rf_travel_model_metadata.json', 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        
        # 모델 로드
        rf_model = joblib.load('rf_travel_model.joblib')
        
        # Q1~Q19 값 추출 (Q4_Val 제외)
        q_vals_for_pred = []
        for i in range(19):
            if i != 3:  # Q4_Val (인덱스 3) 제외
                q_vals_for_pred.append(q_vals_numeric[i])
        
        # DataFrame으로 변환 (컬럼 순서 일치)
        feature_df = pd.DataFrame([q_vals_for_pred], columns=metadata['feature_columns'])
        
        # 예측
        prediction = rf_model.predict(feature_df)[0]
        travti_label = prediction  # 예측 결과를 TraVTI_Label에 저장
    except Exception as e:
        print(f"모델 예측 오류: {e}")
        travti_label = None  # 모델 로드 실패 시 None 저장

    insert_query = "INSERT INTO survey_responses (ID, Base_MBTI, Actual_Label, TraVTI_Label, TraVTI_Vector, Score_EI, Score_SN, Score_TF, Score_JP, Stamina, Alcohol, Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12, Q13, Q14, Q15, Q16, Q17, Q18, Q19, Q20, Q1_Val, Q2_Val, Q3_Val, Q4_Val, Q5_Val, Q6_Val, Q7_Val, Q8_Val, Q9_Val, Q10_Val, Q11_Val, Q12_Val, Q13_Val, Q14_Val, Q15_Val, Q16_Val, Q17_Val, Q18_Val, Q19_Val, Q20_Val) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
    values = [
        survey_id,
        None, None, travti_label, None,
        round(score_ei, 3), round(score_sn, 3), round(score_tf, 3), round(score_jp, 3),
        stamina, alcohol
    ] + answers + q_vals_numeric

    for attempt in range(5):
        try:
            cursor.execute(insert_query, values)
            break
        except sqlite3.OperationalError as e:
            if 'database is locked' in str(e).lower() and attempt < 4:
                time.sleep(0.2 * (attempt + 1))
                continue
            raise

    session['survey_id'] = survey_id
    return {'success': True, 'redirect': '/result', 'survey_id': survey_id}, 200
