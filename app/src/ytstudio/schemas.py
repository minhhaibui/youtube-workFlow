"""Structured-output schemas for every AI step."""
from __future__ import annotations

from pydantic import BaseModel, Field


# ---- Phần C ---------------------------------------------------------------
class AngleRead(BaseModel):
    template: str = Field(description="KHUÔN có đúng MỘT chỗ trống [X]")
    angle: str = Field(description="câu hỏi mà MỌI video của kênh đều trả lời")
    notes: str = ""


class Grouping(BaseModel):
    groups: list[str] = Field(description="tên nhóm VIẾT HOA cho từng dòng, cùng thứ tự, cùng số dòng")


class TopicIdea(BaseModel):
    topic: str
    why: str


class TopicList(BaseModel):
    topics: list[TopicIdea]
    count_new: int


# ---- Dựng kênh ------------------------------------------------------------
class VoiceProfile(BaseModel):
    opening_style: str
    sentence_length: str
    address_form: str
    transitions: str
    closing: str
    rules: list[str]
    sample_lines: list[str]


class ThumbnailRules(BaseModel):
    rules: list[str]
    text_style: str
    face_usage: str
    contrast: str
    suggested_mode: str


class NameIdeas(BaseModel):
    names: list[str]


class AntiClone(BaseModel):
    signature_line: str
    thumbnail_color_motif: str
    citation_style: str


class AestheticLock(BaseModel):
    aesthetic_lock: str = Field(description="~40 từ, chỉ tả nét/màu/đổ bóng/tông; không tả cơ thể")


# ---- Dây chuyền video -----------------------------------------------------
class Idea(BaseModel):
    topic: str
    angle_fit: str
    score: int = Field(description="0-50")
    why: str


class Ideas(BaseModel):
    ideas: list[Idea]


class TitleOption(BaseModel):
    title: str
    why: str


class ThumbConcept(BaseModel):
    concept: str
    emotion: str
    image_prompt: str


class Packaging(BaseModel):
    titles: list[TitleOption]
    recommended: int
    concepts: list[ThumbConcept]
    thumb_text: str = Field(description="3-6 từ, lấy từ tiêu đề, không chép cả câu")


class Fact(BaseModel):
    kind: str = Field(description="timeline | number | sensory | character")
    text: str
    source: str = Field(description="URL hoặc tên nguồn; 'chưa rõ' nếu không chắc")
    confidence: str = Field(description="high | medium | low")


class Research(BaseModel):
    facts: list[Fact]
    angles: list[str]
    open_questions: list[str]


class Script(BaseModel):
    paragraphs: list[str] = Field(description="đoạn đầu tiên là HOOK")
    frame: str = Field(description="list | journey | mystery | compare | problem-solution | chronicle")


class Fix(BaseModel):
    old: str
    new: str


class ScriptQC(BaseModel):
    parallel_count: int
    maxim_count: int
    opinion_count: int
    hook_ok: bool
    facts_outside_table: list[str]
    promise_kept: bool
    score_40: int
    fixes: list[Fix]
    notes: str
    narrative_arc_ok: bool = Field(description="có mạch kể nhân quả rõ, không phải danh sách sự kiện")
    insight_lines: list[str] = Field(description="các câu nêu phân tích/góc nhìn riêng, chép nguyên văn")
    reads_like_reference: bool = Field(description="đọc như bài bách khoa/tóm tắt tài liệu")
    shock_without_story: bool = Field(description="bạo lực/mất mát chỉ để gây sốc, không phục vụ mạch kể")
    advice_on_sensitive: bool = Field(description="khuyên như chuyên gia về sức khoẻ/pháp lý/tài chính/chính trị")
    policy_notes: str = ""


class SceneVisual(BaseModel):
    visual: str
    characters: list[str]
    location: str
    shot: str = Field(description="close | medium | wide | over-shoulder | top-down | detail")
    photo_fit: int = Field(0, description="0-3: cảnh này hợp ẢNH THẬT tư liệu đến đâu (3 = nhắc đúng người/vật/nơi có thật, có ảnh public domain)")
    photo_subject: str = Field("", description="ảnh thật cần tìm: ai/cái gì/ở đâu, cụ thể (tiếng Anh); rỗng nếu photo_fit < 2")
    photo_query: str = Field("", description="từ khoá tìm trên Wikimedia Commons (tiếng Anh, 2-6 từ)")


class SceneVisuals(BaseModel):
    scenes: list[SceneVisual]


class CastItem(BaseModel):
    name: str
    look: str


class Casting(BaseModel):
    characters: list[CastItem]
    locations: list[CastItem]


class Metadata(BaseModel):
    description: str
    tags: list[str]
    chapter_titles: list[str]


class DeliveryLine(BaseModel):
    text: str = Field(description="câu đã viết lại cho TAI nghe, đã đặt sẵn chỗ ngắt nhịp")
    style: str = Field(description="chỉ đạo ngữ điệu cho câu này, tiếng Anh, vd. 'lean in, slower on the number'")


class Delivery(BaseModel):
    lines: list[DeliveryLine]
    notes: str = ""
