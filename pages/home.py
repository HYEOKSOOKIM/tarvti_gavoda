from flask import Blueprint, render_template_string
from shared import COMMON_HEAD, get_header

bp = Blueprint("home", __name__)

@bp.route('/')
def index():
    # 메인 페이지를 렌더링 (TRIP MBTI 소개)
    return render_template_string(f"""
    <!DOCTYPE html><html><head>{COMMON_HEAD}<title>TRIP MBTI</title></head>
    <body class="bg-white">
        {get_header('home')}
        <!-- 메인 콘텐츠 -->
        <main class="pt-20 pb-20 px-6 max-w-3xl mx-auto grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
            <!-- 왼쪽: 텍스트 영역 -->
            <div class="space-y-6">
                <h1 class="text-4xl lg:text-5xl font-extrabold leading-[3rem] lg:leading-[4rem] tracking-tight">어떤 취향이든,<br><span class="text-blue-500">다 맞춰주니까</span></h1>
                <p class="text-base lg:text-lg text-slate-500">Travis는 여러분의 취향에 꼭 맞는 일정을<br>추천해 드립니다.</p>
                <!-- 테스트 시작 버튼 -->
                <a href="/test" class="inline-block bg-blue-500 text-white font-bold py-4 px-10 rounded-full text-lg shadow-lg hover:scale-105 transition-transform">여행성향 알아보기</a>
            </div>
            <!-- 오른쪽: 이미지/카드 영역 -->
            <div class="relative flex justify-end">
                <div class="w-80 h-[480px] bg-white rounded-[2.5rem] shadow-2xl p-8 flex flex-col items-center border border-slate-100">
                    <div class="w-16 h-16 bg-slate-100 rounded-2xl flex items-center justify-center mb-8 mt-10"><span class="material-icons-outlined text-3xl text-slate-400">photo_camera</span></div>
                    <h3 class="text-xl font-bold text-center mb-10">내가 선호하는 여행 스타일은?</h3>
                    <div class="w-full space-y-3">
                        <div class="w-full py-3 px-6 rounded-full border-2 border-blue-500 text-blue-500 font-semibold text-center bg-blue-50">SNS 핫플레이스</div>
                        <div class="w-full py-3 px-6 rounded-full border-2 border-blue-500 text-blue-500 font-semibold text-center bg-blue-50">여유롭게 힐링</div>
                    </div>
                </div>
            </div>
        
        
</main>

        
    </body></html>
    """)

# ========================================
# 페이지 2: MBTI 테스트 페이지
# ========================================
