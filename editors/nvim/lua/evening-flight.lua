local M = {}

function M.apply(name, c)
  vim.o.background = 'dark'
  vim.cmd('highlight clear')
  vim.g.colors_name = name

  local function paint(groups, fg, bg, attrs)
    local style = attrs or {}
    style.fg, style.bg = fg, bg
    for group in groups:gmatch('%S+') do
      vim.api.nvim_set_hl(0, group, style)
    end
  end

  local fg, bg, panel = c.foreground, c.background, c.dark_background
  local line, sel, accent = c.lighter_background, c.selection, c.accent
  paint('Normal SignColumn FoldColumn', fg, bg)
  paint('NormalFloat Pmenu', fg, panel)
  paint('FloatBorder', c.blue, panel)
  paint('WinSeparator', line)
  paint('Cursor TermCursor', bg, accent)
  paint('CursorLine CursorColumn ColorColumn PmenuSbar', nil, line)
  paint('CursorLineNr', accent, line, { bold = true })
  paint('LineNr NonText EndOfBuffer Whitespace', c.muted)
  paint('Visual PmenuSel MatchParen', c.bright_foreground, sel)
  paint('Search', bg, c.bright_yellow)
  paint('IncSearch CurSearch', bg, c.orange)
  paint('StatusLine TabLineSel', c.darker_background, accent, { bold = true })
  paint('StatusLineNC TabLine TabLineFill', c.muted, c.darker_background)
  paint('Folded', c.muted, panel)
  paint('DiffAdd', c.green, line)
  paint('DiffChange', c.blue, line)
  paint('DiffText', c.bright_blue, sel)
  paint('DiffDelete', c.red, panel)
  paint('Error ErrorMsg DiagnosticError Removed', c.red)
  paint('WarningMsg DiagnosticWarn', c.orange)
  paint('DiagnosticInfo Changed', c.blue)
  paint('DiagnosticHint', c.cyan)
  paint('DiagnosticOk MoreMsg Added', c.green)

  paint('Comment', c.muted, nil, { italic = true })
  paint('Constant Number Boolean Float', c.orange)
  paint('String Character', c.green)
  paint('Function Title', c.blue)
  paint('Statement Keyword PreProc', c.magenta)
  paint('Type @constructor', accent)
  paint('Operator Special @module', c.cyan)
  paint('Identifier @variable', fg)
  paint('@variable.builtin', c.brown)
  paint('@variable.parameter @variable.member @property', c.bright_foreground)
  paint('Tag @tag', c.red)
  paint('Delimiter', c.muted)
  paint('Underlined', c.cyan, nil, { underline = true })
  paint('Todo', bg, accent, { bold = true })

  local ansi = {
    bg, c.red, c.green, accent, c.blue, c.magenta, c.cyan, fg,
    c.muted, c.bright_red, c.bright_green, c.bright_yellow,
    c.bright_blue, c.bright_magenta, c.bright_cyan, c.bright_foreground,
  }
  for i, color in ipairs(ansi) do
    vim.g['terminal_color_' .. (i - 1)] = color
  end
end

return M
