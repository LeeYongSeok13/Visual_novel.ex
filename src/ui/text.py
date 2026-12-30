def wrap_text(text, font, max_width):
    lines = []

    # 강제 줄바꿈 처리
    for paragraph in text.split("\n"):
        current_line = ""

        # 글자 단위로 너비 확인
        for char in paragraph:
            test_line = current_line + char

            if font.size(test_line)[0] > max_width and current_line:
                lines.append(current_line)
                current_line = char

            else:
                current_line = test_line

        lines.append(current_line)

    return lines


def draw_wrapped_text(
    screen,
    text,
    font,
    color,
    x,
    y,
    max_width,
    line_gap=8,
):
    # 줄바꿈 처리
    lines = wrap_text(text, font, max_width)

    # 줄 높이 계산
    line_height = font.get_linesize() + line_gap

    # 각 줄 출력
    for index, line in enumerate(lines):
        text_surface = font.render(
            line,
            True,
            color,
        )

        screen.blit(
            text_surface,
            (x, y + index * line_height),
        )