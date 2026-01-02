# -*- coding: utf-8 -*-
"""
Feature-related UI components for the HWP Helper application.
"""
import tkinter as tk
import customtkinter as ctk
from typing import List, Tuple, Callable, Optional

from hwpapi.core import App

from .base_components import GridFrame, ToolTip
from .font_components import FontStyleBtns
from ..services import HwpActionService
from ..config import SettingsManager, GRID_COLUMNS, FONT_FAMILIES, DOUBLE_SPACE_HIGHLIGHT_COLOR, DEFAULT_SHADE_COLOR
from ..utils import get_resource_path


class HwpFeatureFrame(ctk.CTkScrollableFrame):
    """Main frame containing HWP features and tools."""

    def __init__(self, parent, app: App, settings: SettingsManager, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.settings = settings
        self.action_service = HwpActionService(app)
        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        # Font styles section
        FontStyleBtns(self, self.app, self.settings).pack(fill=tk.X, expand=True)

        # Feature sections
        self._create_feature_section("글자 모양 기능", self._get_char_features(), GRID_COLUMNS["features"])
        self._create_feature_section("문단 정렬 기능", self._get_para_features(), GRID_COLUMNS["features"])
        self._create_feature_section("테이블 관련 기능", self._get_table_features(), GRID_COLUMNS["features"])
        self._create_feature_section("페이지 관련 기능", self._get_layout_features(), GRID_COLUMNS["features"])
        self._create_feature_section("메모 관련 기능", self._get_shape_features(), GRID_COLUMNS["features"])
        self._create_feature_section("검토 기능", self._get_review_features(), GRID_COLUMNS["features"])

    def _create_feature_section(self, title: str, features: List[Tuple], n_columns: int):
        """Create a section of feature buttons."""
        ctk.CTkLabel(self, text=title).pack()
        frame = GridFrame(self, n_columns=n_columns)
        frame.pack(fill=tk.X)
        
        for name, command, tooltip_text, image_path in features:
            btn = self._create_feature_button(frame, name, command, tooltip_text, image_path)
            frame.add_widget(btn, pady=2, padx=2, sticky="news")

    def _create_feature_button(self, parent, name: str, command: Callable, 
                             tooltip_text: str, image_path: Optional[str]):
        """Create a feature button with tooltip."""
        btn = ctk.CTkButton(parent, text=name, command=command)
        gif_path = get_resource_path(image_path) if image_path else None
        ToolTip(btn, tooltip_text, gif_path)
        return btn

    def _get_char_features(self) -> List[Tuple[str, Callable, str, Optional[str]]]:
        """Get character formatting features."""
        return [
            (
                "글자키우기\n(alt+shift+E)",
                self.action_service.increase_fontsize,
                "글자 크기를 키웁니다.",
                "assets/increase_fontsize_btn.gif",
            ),
            (
                "글자줄이기\n(alt+shift+R)",
                self.action_service.decrease_fontsize,
                "글자 크기를 줄입니다.",
                "assets/decrease_fontsize_btn.gif",
            ),
            (
                "자간늘리기\n(alt+shift+W)",
                self.action_service.increase_spacing,
                "글자 사이 간격을 늘립니다.",
                "assets/increase_spacing_btn.gif",
            ),
            (
                "자간줄이기\n(alt+shift+N)",
                self.action_service.decrease_spacing,
                "글자 사이 간격을 줄입니다.",
                "assets/decrease_spacing_btn.gif",
            ),
            (
                "빨간색\n(ctrl+M, R)",
                self.action_service.set_text_color_red,
                "글자 색을 붉은 색으로 설정합니다.",
                "assets/set_red_btn.gif",
            ),
            (
                "녹색\n(ctrl+M, G)",
                self.action_service.set_text_color_green,
                "글자 색을 녹색으로 설정합니다.",
                "assets/set_green_btn.gif",
            ),
            (
                "파란색\n(ctrl+M, B)",
                self.action_service.set_text_color_blue,
                "글자 색을 파란색으로 설정합니다.",
                "assets/set_blue_btn.gif",
            ),
            (
                "검은색\n(ctrl+M, K)",
                self.action_service.set_text_color_black,
                "글자 색을 검은 색으로 설정합니다.",
                "assets/set_black_btn.gif",
            ),
            (
                "흰색\n(ctrl+M, W)",
                self.action_service.set_text_color_white,
                "글자색을 흰색으로 설정합니다.",
                "assets/set_white_btn.gif",
            ),
        ]

    def _get_para_features(self) -> List[Tuple[str, Callable, str, Optional[str]]]:
        """Get paragraph formatting features."""
        return [
            (
                "현재위치 들여쓰기\n(shift+tab)",
                self.action_service.set_para_indent,
                "현재 커서 위치에 맞춰 들여쓰기를 적용합니다. 표에서는 ctrl+shift+tab으로 가능합니다.",
                "assets/align_btn.gif",
            ),
            (
                "줄간격 줄이기\n(alt+shift+A)",
                self.action_service.decrease_line_spacing,
                "현재 커서 위치 문장 간격을 줄입니다.",
                "assets/decrease_line_spacing_btn.gif",
            ),
            (
                "줄간격 늘리기\n(alt+shift+Z)",
                self.action_service.increase_line_spacing,
                "현재 커서 위치 문장 간격을 늘립니다.",
                "assets/increase_line_spacing_btn.gif",
            ),
            (
                "왼쪽 정렬\n(ctrl+shift+L)",
                self.action_service.align_left,
                "현재 문장을 왼쪽 정렬 합니다.",
                "assets/align_left_btn.gif",
            ),
            (
                "가운데 정렬\n(ctrl+shift+C)",
                self.action_service.align_center,
                "현재 문장을 가운데 정렬 합니다.",
                "assets/align_center_btn.gif",
            ),
            (
                "오른쪽 정렬\n(ctrl+shift+R)",
                self.action_service.align_right,
                "현재 문장을 오른쪽 정렬 합니다.",
                "assets/align_right_btn.gif",
            ),
            (
                "양쪽 정렬\n(ctrl+shift+M)",
                self.action_service.align_justified,
                "현재 문장을 양쪽 정렬 합니다.",
                "assets/align_justified_btn.gif",
            ),
            (
                "배분 정렬\n(ctrl+shift+T)",
                self.action_service.align_distributed,
                "현재 문장을 배분 정렬 합니다.",
                "assets/align_distributed_btn.gif",
            ),
        ]

    def _get_table_features(self) -> List[Tuple[str, Callable, str, Optional[str]]]:
        """Get table-related features."""
        return [
            (
                "표 테두리",
                lambda: self.action_service.set_cell_border(),
                "선택한 셀영역의 가장 위와 가장 아래 테두리는 굵은 선으로 바꾸고 좌우 끝의 테두리를 없앱니다.",
                "assets/table_border_btn.gif",
            ),
            (
                "헤더 스타일 넣기",
                self.action_service.set_header_style,
                "선택한 셀영역가장 아래 테두리를 두줄로 바꾸고 셀에 연노란 바탕색을 넣습니다.",
                "assets/table_header_btn.gif",
            ),
            (
                "행 삭제하기\n(alt+Delete)",
                self.action_service.delete_row,
                "현재 위치의 행을 지웁니다.",
                "assets/delete_row_btn.gif",
            ),
            (
                "열 삭제하기\n(alt+Delete)",
                self.action_service.delete_column,
                "현재 위치의 열을 지웁니다.",
                "assets/delete_column_btn.gif",
            ),
        ]

    def _get_layout_features(self) -> List[Tuple[str, Callable, str, Optional[str]]]:
        """Get layout and page-related features."""
        hwp_service = self.action_service.app
        return [
            (
                "구역 나누기\n(alt+shift+enter)",
                self.action_service.break_section,
                "구역 나누기를 합니다. 구역이 나누어지면 다른 페이지 여백을 설정하거나 이후부터 페이지 가로 세로를 바꾸는 적용이 가능해 집니다.",
                None,
            ),
            (
                "페이지 나누기\n(ctrl+enter)",
                self.action_service.break_page,
                "다음 페이지부터 시작하도록 합니다. 여러번 엔터를 칠 필요 없이 다음 페이지부터 시작합니다.",
                None,
            ),
            (
                "기안기 여백설정",
                lambda: hwp_service.setup_page(top=30, bottom=15, left=20, right=15, header=0, footer=15, gutter=0),
                "페이지여백을 KOICA 공문 기안기에 맞춰 설정합니다.",
                None,
            ),
            (
                "일반 여백설정",
                lambda: hwp_service.setup_page(),
                "페이지여백을 좌우를 20mm, 위는 20mm, 머리말 15mm 아래는 15mm, 꼬리말 5mm, 제본 0mm로 설정합니다.",
                None,
            ),
        ]

    def _get_shape_features(self) -> List[Tuple[str, Callable, str, Optional[str]]]:
        """Get shape and memo-related features."""
        return [
            (
                "윗첨자\n(alt+shift+P)",
                self.action_service.super_script,
                "선택한 영역을 윗첨자, 혹은 원래 형태로 바꿉니다.",
                "assets/super_script_btn.gif",
            ),
            (
                "미주넣기\n(ctrl+N+E)",
                self.action_service.insert_endnote,
                "현재 위치에 번호를 표시하고 마지막 페이지에 설명을 적을 수 있는 미주를 추가합니다.",
                "assets/endnote_btn.gif",
            ),
            (
                "각주넣기\n(ctrl+N+N)",
                self.action_service.insert_footnote,
                "현재 위치에 번호를 표시하고 현재 페이지 아래쪽에 설명을 추가합니다.",
                "assets/footnote_btn.gif",
            ),
            (
                "메모넣기",
                self.action_service.insert_memo,
                "메모를 넣습니다.",
                "assets/add_memo_btn.gif",
            ),
            (
                "메모지우기",
                self.action_service.delete_memo,
                "메모를 지웁니다.",
                "assets/remove_memo_btn.gif",
            ),
        ]

    def _get_review_features(self) -> List[Tuple[str, Callable, str, Optional[str]]]:
        """Get review and editing features."""
        return [
            (
                "연속 공백 색칠하기",
                lambda: self.action_service.color_double_spaces(DOUBLE_SPACE_HIGHLIGHT_COLOR),
                "공백이 연속해서 들어가 있는 경우 주황색으로 음영색을 칠합니다.",
                None,
            ),
            (
                "공백 색 지우기",
                lambda: self.action_service.uncolor_double_spaces(DOUBLE_SPACE_HIGHLIGHT_COLOR, DEFAULT_SHADE_COLOR),
                "공백의 음영색을 지웁니다.",
                None,
            ),
            (
                "Bold 처리 폰트로 변환하기",
                lambda: self.action_service.process_font_families(FONT_FAMILIES),
                "Kopub 볼드 처리 글자를 볼드를 폰트를 바꿔 줍니다.",
                None,
            ),
        ]
